# Votes Predictor - Web Application

A Flask-based web application that predicts voting preferences based on social media usage patterns using a Decision Tree machine learning model.

## Features

- **User Authentication**: Secure login and registration system
- **Session Management**: Each user has their own secure session
- **ML Predictions**: Real-time voting preference predictions
- **Responsive Design**: Modern, mobile-friendly interface
- **Database**: SQLite database for user management

## Installation

1. **Clone or navigate to the project directory**:
```bash
cd "c:\Users\USER\felix github projects\Votes-predicting-model-based-on-Social-Media-Usage-SMU-"
```

2. **Install dependencies**:
```bash
.venv\Scripts\pip install -r requirements.txt
```

Or install individually:
```bash
.venv\Scripts\pip install flask flask-sqlalchemy flask-login werkzeug pandas scikit-learn joblib
```

## Running the Application

1. **Activate virtual environment** (if needed):
```bash
.venv\Scripts\activate
```

2. **Run the Flask app**:
```bash
.venv\Scripts\python app.py
```

3. **Open your browser** and navigate to:
```
http://localhost:5000
```

## Usage

1. **Register**: Create a new account with username, email, and password
2. **Login**: Use your credentials to access the application
3. **Dashboard**: View welcome message and access prediction feature
4. **Make Prediction**: Enter social media usage data to get voting preference predictions
5. **Logout**: Exit your session when done

## File Structure

```
project-root/
├── app.py                          # Main Flask application
├── requirements.txt                # Python dependencies
├── SOCIALS.csv                     # Social media data (optional)
├── decision_tree_model.pkl         # Trained ML model
├── votes_model.db                  # SQLite database (created on first run)
└── templates/
    ├── login.html                  # Login page
    ├── register.html               # Registration page
    ├── dashboard.html              # Main dashboard
    └── predict.html                # Prediction form
```

## Model Information

- **Algorithm**: Decision Tree Classifier
- **Features Used**:
  - Age
  - Twitter Usage
  - Facebook Usage
  - Instagram Usage
  - LinkedIn Usage
  - Sentiment Score

- **Target Variable**: Voting Preference (Candidate A or B)

## Security Features

- Password hashing with werkzeug.security
- Flask-Login for session management
- SQLAlchemy ORM for database operations
- CSRF protection through Flask forms
- User-specific session data

## Customization

### Change Secret Key
Edit `app.py` and replace:
```python
app.config['SECRET_KEY'] = 'your-secret-key-change-this'
```

### Add More Features
You can extend the app by:
- Adding user profiles
- Storing prediction history
- Adding analytics dashboard
- Implementing role-based access

## Troubleshooting

- **ModuleNotFoundError**: Ensure all packages are installed: `pip install -r requirements.txt`
- **Database error**: Delete `votes_model.db` to reset the database
- **Port 5000 in use**: Change port in `app.py`: `app.run(debug=True, port=5001)`

## License

This project is provided as-is for educational purposes.
