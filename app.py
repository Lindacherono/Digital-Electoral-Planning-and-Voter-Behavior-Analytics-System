from flask import Flask, render_template, request, redirect, url_for, flash, session
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, UserMixin, login_user, logout_user, login_required, current_user
from werkzeug.security import generate_password_hash, check_password_hash
import pandas as pd
import joblib
import os
from sklearn.tree import DecisionTreeClassifier
from sklearn.preprocessing import LabelEncoder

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

    def set_password(self, password):
        self.password = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password, password)

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# Load the trained model
try:
    model = joblib.load('decision_tree_model.pkl')
except:
    print("Warning: Model not found. Training a new model...")
    # Train a new model if not found
    csv_path = 'SOCIALS.csv'
    if not os.path.exists(csv_path):
        felo = pd.DataFrame({
            'Voter ID': [1, 2, 3, 4, 5, 6, 7, 8],
            'Age': [25, 30, 28, 35, 32, 27, 29, 31],
            'Twitter Usage': [10, 15, 12, 20, 18, 14, 16, 13],
            'Facebook Usage': [50, 60, 55, 70, 65, 58, 62, 60],
            'Instagram Usage': [30, 40, 35, 45, 42, 38, 40, 39],
            'LinkedIn Usage': [5, 8, 6, 10, 9, 7, 8, 8],
            'Sentiment Score': [0.5, 0.6, 0.55, 0.7, 0.65, 0.58, 0.62, 0.6],
            'Voting Preference': ['Candidate A', 'Candidate B', 'Candidate A', 'Candidate B', 'Candidate A', 'Candidate B', 'Candidate A', 'Candidate B']
        })
    else:
        felo = pd.read_csv(csv_path)
    
    X = felo.drop('Voting Preference', axis=1)
    y = felo['Voting Preference']
    model = DecisionTreeClassifier(criterion='entropy', random_state=62)
    model.fit(X, y)
    joblib.dump(model, 'decision_tree_model.pkl')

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

        user = User(username=username, email=email)
        user.set_password(password)
        db.session.add(user)
        db.session.commit()

        flash('Registration successful! Please login.', 'success')
        return redirect(url_for('login'))

    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')

        user = User.query.filter_by(username=username).first()

        if user and user.check_password(password):
            login_user(user)
            session['user_id'] = user.id
            flash(f'Welcome, {username}!', 'success')
            return redirect(url_for('dashboard'))
        else:
            flash('Invalid username or password!', 'danger')

    return render_template('login.html')

@app.route('/dashboard')
@login_required
def dashboard():
    return render_template('dashboard.html', username=current_user.username)

@app.route('/predict', methods=['GET', 'POST'])
@login_required
def predict():
    prediction = None
    if request.method == 'POST':
        try:
            input_data = {
                'Voter ID': float(request.form.get('voter_id', 1)),
                'Age': float(request.form.get('age')),
                'Twitter Usage': float(request.form.get('twitter_usage')),
                'Facebook Usage': float(request.form.get('facebook_usage')),
                'Instagram Usage': float(request.form.get('instagram_usage')),
                'LinkedIn Usage': float(request.form.get('linkedin_usage')),
                'Sentiment Score': float(request.form.get('sentiment_score')),
            }
            
            input_df = pd.DataFrame([input_data])
            prediction = model.predict(input_df)[0]
            flash(f'Prediction: {prediction}', 'success')
        except Exception as e:
            flash(f'Error: {str(e)}', 'danger')

    return render_template('predict.html', prediction=prediction)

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
