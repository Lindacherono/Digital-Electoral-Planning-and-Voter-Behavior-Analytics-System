from flask import Flask, render_template, request, redirect, url_for, flash, session, abort
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, UserMixin, login_user, logout_user, login_required, current_user
from werkzeug.security import generate_password_hash, check_password_hash
from werkzeug.utils import secure_filename
import pandas as pd
import joblib
import os
from sklearn.tree import DecisionTreeClassifier
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.model_selection import train_test_split
from io import StringIO
from flask import make_response
from functools import wraps
from datetime import datetime
from sqlalchemy.exc import OperationalError
from sqlalchemy import text

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-change-this'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///votes_model.db'

db = SQLAlchemy(app)
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

# Database Model for User
class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password = db.Column(db.String(120), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    is_admin = db.Column(db.Boolean, default=False, nullable=False)

    def set_password(self, password):
        self.password = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password, password)


class Log(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True)
    action = db.Column(db.String(255), nullable=False)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f"<Log {self.id} {self.action} {self.timestamp}>"

@login_manager.user_loader
def load_user(user_id):
    try:
        return User.query.get(int(user_id))
    except OperationalError as e:
        # Handle missing 'is_admin' column in existing SQLite DB by adding it
        msg = str(e).lower()
        if 'no such column' in msg and 'is_admin' in msg:
            try:
                with db.engine.begin() as conn:
                    conn.execute(text("ALTER TABLE user ADD COLUMN is_admin BOOLEAN DEFAULT 0"))
                # retry query
                return User.query.get(int(user_id))
            except Exception:
                db.session.rollback()
                raise
        raise


def log_action(user_id, action):
    try:
        entry = Log(user_id=user_id, action=action)
        db.session.add(entry)
        db.session.commit()
    except Exception:
        db.session.rollback()

# Load the trained model and encoders
model = None
encoders = {}
try:
    model = joblib.load('decision_tree_model.pkl')
    encoders = joblib.load('encoders.pkl')
except:
    print("Warning: Model not found. Training a new model...")
    # Train a new model if not found
    csv_path = 'SOCIALS.csv'
    if not os.path.exists(csv_path):
        felo = pd.DataFrame({
            'Voter ID': [1, 2, 3, 4, 5, 6, 7, 8],
            'Age': [25, 30, 28, 35, 32, 27, 29, 31],
            'Gender': ['Male', 'Female', 'Male', 'Female', 'Male', 'Female', 'Male', 'Female'],
            'Location Type': ['Urban', 'Rural', 'Urban', 'Suburban', 'Urban', 'Rural', 'Suburban', 'Urban'],
            'Education': ['Bachelor', 'Master', 'High School', 'Bachelor', 'Master', 'High School', 'Bachelor', 'Master'],
            'Media Source': ['Social Media', 'TV', 'Social Media', 'TV', 'Social Media', 'TV', 'Social Media', 'TV'],
            'Sentiment Score': [0.5, 0.6, 0.55, 0.7, 0.65, 0.58, 0.62, 0.6],
            'Voting Preference': ['Candidate A', 'Candidate B', 'Candidate A', 'Candidate B', 'Candidate A', 'Candidate B', 'Candidate A', 'Candidate B']
        })
    else:
        felo = pd.read_csv(csv_path)
    
    # Encode categorical variables and save encoders
    encoders = {}
    categorical_cols = ['Gender', 'Location Type', 'Education', 'Media Source', 'Voting Preference']
    felo_encoded = felo.copy()
    
    for col in categorical_cols:
        if col in felo_encoded.columns:
            le = LabelEncoder()
            # Get all unique values and fit the encoder with them first
            unique_vals = felo_encoded[col].unique()
            le.fit(unique_vals)
            felo_encoded[col] = le.transform(felo_encoded[col])
            encoders[col] = le
            print(f"Encoder for {col}: {list(le.classes_)}")
    
    # Use non-target features for X
    feature_cols = ['Age', 'Gender', 'Location Type', 'Education', 'Media Source', 'Sentiment Score']
    X = felo_encoded[feature_cols]
    y = felo_encoded['Voting Preference']
    
    model = DecisionTreeClassifier(criterion='entropy', random_state=62)
    model.fit(X, y)
    joblib.dump(model, 'decision_tree_model.pkl')
    joblib.dump(encoders, 'encoders.pkl')
    print(f"Model trained with features: {feature_cols}")

# Routes
@app.route('/')
def index():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    return redirect(url_for('login'))

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')
        confirm_password = request.form.get('confirm_password')

        if password != confirm_password:
            flash('Passwords do not match!', 'danger')
            return redirect(url_for('register'))

        if User.query.filter_by(username=username).first():
            flash('Username already exists!', 'danger')
            return redirect(url_for('register'))

        if User.query.filter_by(email=email).first():
            flash('Email already exists!', 'danger')
            return redirect(url_for('register'))

        # If this is the first user in the system, make them admin
        is_admin = False
        if User.query.count() == 0:
            is_admin = True

        user = User(username=username, email=email, is_admin=is_admin)
        user.set_password(password)
        db.session.add(user)
        db.session.commit()

        log_action(user.id, 'User registered')

        flash('Registration successful! Please login.', 'success')
        return redirect(url_for('login'))

    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        email= request.form.get('email')
        password = request.form.get('password')

        user = User.query.filter_by(email=email).first()
        

        if user and user.check_password(password):
            login_user(user)
            session['user_id'] = user.id
            flash(f'Welcome, {username}!', 'success')
            log_action(user.id, 'User logged in')
            return redirect(url_for('dashboard'))
        else:
            flash('Invalid username or password!', 'danger')

    return render_template('login.html')

@app.route('/dashboard')
@login_required
def dashboard():
    return render_template('dashboard.html', username=current_user.username)


def admin_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated or not getattr(current_user, 'is_admin', False):
            flash('Administrator access required.', 'danger')
            return redirect(url_for('dashboard'))
        return f(*args, **kwargs)
    return decorated_function


@app.route('/admin')
@login_required
@admin_required
def admin():
    return render_template('admin.html')


@app.route('/admin/monitor')
@login_required
@admin_required
def admin_monitor():
    # Compute model performance if data available
    metrics = None
    csv_path = 'SOCIALS.csv'
    if os.path.exists(csv_path):
        try:
            df = pd.read_csv(csv_path)
            if 'Voting Preference' in df.columns:
                # Define required columns
                feature_cols = ['Age', 'Gender', 'Location Type', 'Education', 'Media Source', 'Sentiment Score']
                all_required_cols = feature_cols + ['Voting Preference']
                
                # Filter to only required columns to avoid feature mismatch errors
                df_filtered = df[all_required_cols].copy()
                df_encoded = df_filtered.copy()
                
                # Encode categorical variables using saved encoders
                for col in ['Gender', 'Location Type', 'Education', 'Media Source']:
                    if col in encoders and col in df_encoded.columns:
                        try:
                            df_encoded[col] = encoders[col].transform(df_encoded[col])
                        except Exception as encode_err:
                            print(f'Warning encoding {col}: {encode_err}')
                
                # Use only feature columns (strictly those used in training)
                X = df_encoded[feature_cols]
                y_raw = df_filtered['Voting Preference']
                
                # Encode target
                if 'Voting Preference' in encoders:
                    y = encoders['Voting Preference'].transform(y_raw)
                else:
                    y = y_raw
                
                X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.4, random_state=65)
                preds = model.predict(X_test)
                acc = accuracy_score(y_test, preds)
                report = classification_report(y_test, preds, output_dict=True, zero_division=0)
                conf = confusion_matrix(y_test, preds).tolist()
                metrics = {
                    'accuracy': acc,
                    'report': report,
                    'confusion': conf,
                    'n_samples': len(df_filtered)
                }
        except Exception as e:
            print(f'Error computing metrics: {e}')

    users = User.query.order_by(User.id).all()
    return render_template('admin_monitor.html', metrics=metrics, users=users)


@app.route('/admin/export_users')
@login_required
@admin_required
def admin_export_users():
    users = User.query.order_by(User.id).all()
    si = StringIO()
    si.write('id,username,email,is_admin\n')
    for u in users:
        si.write(f'{u.id},{u.username},{u.email},{int(bool(u.is_admin))}\n')
    output = make_response(si.getvalue())
    output.headers["Content-Disposition"] = "attachment; filename=users.csv"
    output.headers["Content-type"] = "text/csv"
    return output


@app.route('/admin/upload_csv', methods=['POST'])
@login_required
@admin_required
def admin_upload_csv():
    global model, encoders
    
    try:
        # Check if file is present
        if 'csv_file' not in request.files:
            flash('No file uploaded', 'danger')
            return redirect(url_for('admin'))
        
        file = request.files['csv_file']
        if file.filename == '':
            flash('No file selected', 'danger')
            return redirect(url_for('admin'))
        
        if not file.filename.endswith('.csv'):
            flash('File must be a CSV', 'danger')
            return redirect(url_for('admin'))
        
        # Read CSV
        df = pd.read_csv(file)
        
        # Validate required columns
        required_cols = ['Age', 'Gender', 'Location Type', 'Education', 'Media Source', 'Sentiment Score', 'Voting Preference']
        missing_cols = [col for col in required_cols if col not in df.columns]
        if missing_cols:
            flash(f'CSV missing required columns: {", ".join(missing_cols)}', 'danger')
            return redirect(url_for('admin'))
        
        # Encode categorical variables and train model
        encoders = {}
        categorical_cols = ['Gender', 'Location Type', 'Education', 'Media Source', 'Voting Preference']
        df_encoded = df.copy()
        
        for col in categorical_cols:
            if col in df_encoded.columns:
                le = LabelEncoder()
                unique_vals = df_encoded[col].unique()
                le.fit(unique_vals)
                df_encoded[col] = le.transform(df_encoded[col])
                encoders[col] = le
                print(f"Encoder for {col}: {list(le.classes_)}")
        
        # Train model
        feature_cols = ['Age', 'Gender', 'Location Type', 'Education', 'Media Source', 'Sentiment Score']
        X = df_encoded[feature_cols]
        y = df_encoded['Voting Preference']
        
        model = DecisionTreeClassifier(criterion='entropy', random_state=62)
        model.fit(X, y)
        
        # Save model and encoders
        joblib.dump(model, 'decision_tree_model.pkl')
        joblib.dump(encoders, 'encoders.pkl')
        
        # Log the action
        log_action(current_user.id, f'Model retrained with new CSV: {df.shape[0]} rows, {len(feature_cols)} features')
        
        flash(f'Model successfully retrained with {df.shape[0]} rows of data!', 'success')
    except Exception as e:
        log_action(current_user.id, f'CSV upload error: {str(e)}')
        flash(f'Error processing CSV: {str(e)}', 'danger')
    
    return redirect(url_for('admin'))


@app.route('/admin/users')
@login_required
@admin_required
def admin_users():
    users = User.query.order_by(User.id).all()
    return render_template('admin_users.html', users=users)


@app.route('/admin/user/<int:user_id>/promote', methods=['POST'])
@login_required
@admin_required
def admin_promote(user_id):
    if user_id == current_user.id:
        flash('You cannot change your own admin status.', 'danger')
        return redirect(url_for('admin_users'))
    user = User.query.get_or_404(user_id)
    user.is_admin = not user.is_admin
    db.session.commit()
    log_action(current_user.id, f'Toggled admin for user {user.username} (id={user.id})')
    flash('User admin status updated.', 'success')
    return redirect(url_for('admin_users'))


@app.route('/admin/user/<int:user_id>/delete', methods=['POST'])
@login_required
@admin_required
def admin_delete(user_id):
    if user_id == current_user.id:
        flash('You cannot delete your own account.', 'danger')
        return redirect(url_for('admin_users'))
    user = User.query.get_or_404(user_id)
    db.session.delete(user)
    db.session.commit()
    log_action(current_user.id, f'Deleted user {user.username} (id={user.id})')
    flash('User deleted.', 'success')
    return redirect(url_for('admin_users'))


@app.route('/admin/logs')
@login_required
@admin_required
def admin_logs():
    logs = Log.query.order_by(Log.timestamp.desc()).limit(500).all()
    users_map = {u.id: u.username for u in User.query.all()}
    return render_template('admin_logs.html', logs=logs, users_map=users_map)

@app.route('/predict', methods=['GET', 'POST'])
@login_required
def predict():
    prediction = None
    custom_candidate = None
    if request.method == 'POST':
        try:
            # Get form values
            age = float(request.form.get('age'))
            gender = request.form.get('gender')
            location_type = request.form.get('location_type')
            education = request.form.get('education')
            media_source = request.form.get('media_source')
            sentiment_score = float(request.form.get('sentiment_score'))
            custom_candidate = request.form.get('candidate_name', '').strip()
            
            # Create input data dict
            input_data = {
                'Age': age,
                'Gender': gender,
                'Location Type': location_type,
                'Education': education,
                'Media Source': media_source,
                'Sentiment Score': sentiment_score,
            }
            
            # Encode categorical variables using saved encoders
            input_encoded = input_data.copy()
            for col in ['Gender', 'Location Type', 'Education', 'Media Source']:
                if col in encoders:
                    try:
                        # Check if value exists in encoder classes
                        if input_data[col] not in encoders[col].classes_:
                            # If not, retrain encoder with the new value
                            csv_path = 'SOCIALS.csv'
                            if os.path.exists(csv_path):
                                df = pd.read_csv(csv_path)
                                all_vals = list(df[col].unique()) + [input_data[col]]
                                encoders[col].fit(all_vals)
                        input_encoded[col] = encoders[col].transform([input_data[col]])[0]
                    except Exception as e:
                        flash(f'Error with {col} value "{input_data[col]}": {str(e)}', 'danger')
                        log_action(current_user.id, f'Prediction error in {col}: {str(e)}')
                        return render_template('predict.html', prediction=prediction, custom_candidate=custom_candidate)
            
            # Create DataFrame with correct feature order
            feature_cols = ['Age', 'Gender', 'Location Type', 'Education', 'Media Source', 'Sentiment Score']
            input_df = pd.DataFrame([input_encoded])
            input_df = input_df[feature_cols]
            
            # Make prediction
            pred_encoded = model.predict(input_df)[0]
            
            # Decode prediction back to original label
            if 'Voting Preference' in encoders:
                prediction = encoders['Voting Preference'].inverse_transform([pred_encoded])[0]
            else:
                prediction = pred_encoded
            
            # Log with custom candidate info if provided
            log_msg = f'Prediction requested: {input_data} => {prediction}'
            if custom_candidate:
                log_msg += f' (Candidate: {custom_candidate})'
            
            flash(f'Prediction: {prediction}', 'success')
            log_action(current_user.id, log_msg)
        except Exception as e:
            log_action(current_user.id, f'Prediction error: {str(e)}')
            flash(f'Error: {str(e)}', 'danger')

    return render_template('predict.html', prediction=prediction, custom_candidate=custom_candidate)

@app.route('/logout')
@login_required
def logout():
    logout_user()
    flash('You have been logged out.', 'success')
    return redirect(url_for('login'))

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)
