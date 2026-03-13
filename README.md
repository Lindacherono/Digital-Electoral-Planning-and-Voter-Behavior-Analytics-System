# Voter Prediction System

**A modern, AI-driven platform that predicts voting preferences based on demographic and media exposure data, featuring a professional Instagram-inspired user interface with comprehensive admin controls.**

---

## Project Overview

This system combines scikit-learn machine learning with a full-stack Flask web application to provide:

- **Prediction Engine**: DecisionTree classifier predicting voting preference from 6 demographic/media features
- **User Authentication**: Secure login/registration with session management
- **Admin Dashboard**: User management, model retraining, performance monitoring, and audit logging
- **Analytics**: Real-time model metrics (accuracy, confusion matrix, classification reports)
- **Modern UI**: Instagram-inspired glass-morphism design with dark theme and smooth animations

---

## Key Features

### For Regular Users
- **Intuitive Prediction Form**: Guided input with dropdowns, sliders, and sample data
- **Real-Time Feedback**: Instant result display with confidence indicators
- **Custom Candidates**: Enter your own candidate name for comparison
- **Privacy-First**: Secure sessions with encrypted passwords

### For Administrators
- **User Management**: Promote/demote admins, remove users with audit trails
- **Model Retraining**: Upload new CSV files to retrain the model dynamically
- **Performance Monitoring**: View accuracy, confusion matrices, classification metrics
- **Audit Logs**: Complete system activity log for compliance and debugging
- **Data Export**: CSV export of all registered users

---

## System Architecture

```
┌─────────────────────────────────────────────────────────┐
│                   Frontend (Jinja2 Templates)            │
│  Login | Register | Dashboard | Predict | Admin Pages   │
└──────────────────────┬──────────────────────────────────┘
                       │
┌──────────────────────▼──────────────────────────────────┐
│              Flask Web Application (app.py)              │
│  Routes, Authentication, File Handling, ML Integration  │
└──────────────────┬───────────────────────────────────────┘
                   │
        ┌──────────┼──────────┐
        │          │          │
   ┌────▼──┐  ┌───▼───┐  ┌──▼────────┐
   │SQLite │  │ ML    │  │ Encoders  │
   │  DB   │  │ Model │  │ (joblib)  │
   │       │  │ (pkl) │  │           │
   └───────┘  └───────┘  └───────────┘
```

### Technology Stack
| Layer | Technology |
|-------|-----------|
| **Frontend** | Bootstrap 5.1.3, Jinja2, Custom CSS |
| **Backend** | Flask 2.x, SQLAlchemy ORM |
| **Authentication** | Flask-Login, werkzeug password hashing |
| **ML Engine** | scikit-learn DecisionTree, pandas, joblib |
| **Database** | SQLite3 |

---

## ML Model Details

### Model Type
**DecisionTree Classifier** with entropy criterion for voting preference prediction

### Features (Input)
| Feature | Type | Values |
|---------|------|--------|
| **Age** | Numeric | 16-120 |
| **Gender** | Categorical | Male, Female |
| **Location Type** | Categorical | Urban, Rural, Suburban |
| **Education** | Categorical | High School, Bachelor, Master |
| **Media Source** | Categorical | TV, Social Media, Radio, Newspaper |
| **Sentiment Score** | Numeric | -1.0 to +1.0 |

### Target (Output)
**Voting Preference** (Categorical): Binary or multi-class prediction encoded during training

### Training Data
- **Format**: CSV with 7 columns (6 features + 1 target)
- **Upload**: Via admin panel at `/admin`
- **Persistence**: Model saved as `decision_tree_model.pkl`
- **Encoders**: Categorical encoders saved as `encoders.pkl`

---

## Getting Started

### Prerequisites
- Python 3.8+
- pip (Python package manager)
- ~100MB disk space
- Modern web browser

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd Votes-predicting-model-based-on-Social-Media-Usage-SMU-
   ```

2. **Create virtual environment**
   ```bash
   python -m venv .venv
   .venv\Scripts\activate  # Windows
   # or
   source .venv/bin/activate  # macOS/Linux
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**
   ```bash
   python app.py
   ```
   
   Server starts at `http://localhost:5000`

### First-Time Setup

1. **Create admin user** (optional)
   ```bash
   python create_admin.py
   # Default: username=admin, password=adminpass
   ```

2. **Upload training data** (required for predictions)
   - Log in as admin
   - Navigate to `/admin`
   - Upload CSV with columns: `Age`, `Gender`, `Location Type`, `Education`, `Media Source`, `Sentiment Score`, `Voting Preference`
   - Model retrains automatically

3. **Create regular user account**
   - Navigate to `/register`
   - Enter username, email, password
   - Log in and start making predictions

---

## Usage Guide

### Making Predictions

1. **Log in** to your account
2. **Navigate** to "Make Prediction" from dashboard
3. **Fill form**:
   - Select demographics (gender, location, education)
   - Choose primary news source
   - Adjust sentiment slider (-1 = negative, +1 = positive)
   - Optionally enter candidate name
4. **Click** "Generate Prediction"
5. **View** result with confidence indicator

**Tip**: Use "Use Example Data" button to populate form with sample values.

### Admin Functions

#### User Management
- Navigate to `/admin/users`
- **Promote**: Grant admin privileges to user
- **Demote**: Remove admin privileges
- **Delete**: Permanently remove user (with confirmation)

#### Model Retraining
- Navigate to `/admin`
- Upload new CSV file
- System validates columns and retrains model
- Old model backed up automatically

#### Performance Monitoring
- Navigate to `/admin/monitor`
- View live accuracy metrics
- Analyze confusion matrix and classification reports
- Export user list as CSV

#### Audit Logs
- Navigate to `/admin/logs`
- View all system activity chronologically
- Track user actions for compliance
- Download logs for external audit

---

## Project Structure

```
Votes-predicting-model-based-on-Social-Media-Usage-SMU-/
├── app.py                          # Main Flask application
├── requirements.txt                # Python dependencies
├── create_admin.py                 # Admin user creation script
├── decision_tree_model.pkl         # Trained ML model (generated)
├── encoders.pkl                    # Categorical encoders (generated)
├── votes_model.db                  # SQLite database (generated)
├── SOCIALS.csv                     # Training data (upload via UI)
├── static/
│   └── css/
│       └── main.css               # Global styles with glass-morphism
├── templates/
│   ├── login.html                 # Authentication entry point
│   ├── register.html              # User registration page
│   ├── dashboard.html             # Main hub with 6-feature overview
│   ├── predict.html               # Prediction form interface
│   ├── admin.html                 # Admin dashboard
│   ├── admin_users.html           # User management interface
│   ├── admin_logs.html            # Audit log viewer
│   └── admin_monitor.html         # Model metrics dashboard
├── DESIGN_SYSTEM.md               # Component library & design documentation
├── DESIGN_CASE_STUDY.md           # Full UI/UX case study
└── README.md                      # This file
```

---

## Design System

The application implements a **modern Instagram-inspired aesthetic** with:

- **Color Palette**: Dark theme (`#0f1419`) with blue, teal, and amber accents
- **Glass-Morphism**: Frosted glass panels with backdrop blur on all major containers
- **Typography**: Clean sans-serif with uppercase section headers for authority
- **Animations**: Subtle fade-ins, glow-pulse effects, and smooth transitions
- **Responsive Design**: Mobile-first approach, tested on all breakpoints
- **Accessibility**: WCAG AA compliant with clear focus states and semantic HTML

**Detailed Design Documentation**: See [DESIGN_SYSTEM.md](DESIGN_SYSTEM.md)

**UI/UX Case Study**: See [DESIGN_CASE_STUDY.md](DESIGN_CASE_STUDY.md)

---

## Security Features

### Authentication & Authorization
- Passwords hashed with werkzeug security
- Session-based authentication with Flask-Login
- Admin-required decorators on sensitive routes
- CSRF protection via Flask session handling

### Data Protection
- SQLite database with proper schema
- Secure file upload validation (CSV only, size limits)
- Input sanitization for form fields
- No sensitive data in client-side storage

### Audit & Compliance
- Complete activity logging system
- Admin action audit trail
- User login/logout tracking
- Prediction request logging

---

## Testing

### Manual Testing Checklist

**Authentication**
- [ ] Register new user successfully
- [ ] Login with correct credentials
- [ ] Login fails with wrong password
- [ ] Session persists across page reloads
- [ ] Logout clears session

**Predictions**
- [ ] Form validates empty fields
- [ ] Sample data populates correctly
- [ ] Clear button resets form
- [ ] Prediction generates and displays
- [ ] Custom candidate name appears in result

**Admin Functions**
- [ ] CSV upload validates required columns
- [ ] Invalid CSV shows appropriate error
- [ ] Model retrains successfully
- [ ] Promote/demote works correctly
- [ ] Delete user shows confirmation
- [ ] Logs display all system activity

### Test Data
```csv
Age,Gender,Location Type,Education,Media Source,Sentiment Score,Voting Preference
35,Male,Urban,Bachelor,Social Media,0.65,Candidate A
42,Female,Suburban,Master,TV,-0.15,Candidate B
28,Male,Rural,High School,Radio,0.30,Candidate A
55,Female,Urban,Bachelor,Newspaper,0.45,Candidate B
```

---

## Troubleshooting

### "Feature names don't match" Error
**Cause**: CSV has extra columns (like "Voter ID") not in training set  
**Solution**: Use only required columns: Age, Gender, Location Type, Education, Media Source, Sentiment Score, Voting Preference

### "Module not found: pandas"
**Cause**: Dependencies not installed  
**Solution**: Run `pip install -r requirements.txt`

### "Database is locked"
**Cause**: Multiple Flask processes accessing SQLite simultaneously  
**Solution**: Use single Flask app instance or upgrade to PostgreSQL

### Predictions not generating
**Cause**: Model not trained (no SOCIALS.csv or encoders.pkl)  
**Solution**: Upload training CSV via `/admin` first

---

## Performance Metrics

| Metric | Value |
|--------|-------|
| **Prediction Latency** | ~50ms |
| **Page Load Time** | ~1.2s (including model init) |
| **Database Queries** | < 10 per request |
| **Model File Size** | ~15KB |
| **CSS File Size** | ~50KB |

---

## API Endpoints

### Authentication
- `POST /register` — Create new user account
- `POST /login` — Authenticate user
- `GET /logout` — End session

### User Features
- `GET /dashboard` — Main hub with prediction CTA
- `GET /predict` — Prediction form page
- `POST /predict` — Submit prediction request

### Admin Only
- `GET /admin` — Admin dashboard with CSV upload
- `GET /admin/users` — User management interface
- `POST /admin/user/<id>/promote` — Grant admin privileges
- `POST /admin/user/<id>/delete` — Remove user
- `GET /admin/logs` — Audit log viewer
- `GET /admin/monitor` — Model performance metrics
- `POST /admin/upload_csv` — Retrain model with new data
- `GET /admin/export_users` — Download user list as CSV

---

## Dependencies

See `requirements.txt`:
```
Flask==2.3.0
Flask-SQLAlchemy==3.0.0
Flask-Login==0.6.2
pandas==2.0.0
scikit-learn==1.2.0
joblib==1.2.0
Werkzeug==2.3.0
```

---

## Development Roadmap

### Completed
- Machine learning model training & prediction
- Web application with Flask
- User authentication & session management
- Admin dashboard with user management
- Model retraining via CSV upload
- Comprehensive audit logging
- Modern Instagram-inspired UI design
- Responsive design for all breakpoints

### In Progress
- Light mode toggle
- Enhanced error handling
- Loading state indicators
- Feature importance visualization

### Planned
- Mobile app (React Native)
- API endpoints for third-party integration
- Real-time collaboration features
- Advanced analytics dashboard
- Multilingual support

---

## Contributing

Contributions welcome! Please:
1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open pull request

### Contributors

- Lindah Cherono (Cheronolindah5@gmail.com) — Public Administration (model governance; public administration guidelines and terminology)
  - See `DOCUMENTATION.md` for the Public Administration use case: "Digital Electoral Planning and Voter Behavior Analytics System"

---

## License

This project is licensed under the MIT License — see [LICENSE](LICENSE) file for details.

---

## Contact & Support

**Project Lead**: Development Team  
**Last Updated**: December 2025  
**Questions?**: Check [DESIGN_CASE_STUDY.md](DESIGN_CASE_STUDY.md) for detailed explanation of design decisions.

---

## Educational Value

This project demonstrates:
- End-to-end machine learning pipeline
- Full-stack web application development
- Database design and ORM usage
- User authentication & authorization
- Modern UI/UX design principles
- Responsive web design
- API design and RESTful principles
- Security best practices
- Audit logging and compliance

**Perfect for**: Portfolio projects, final-year computer science coursework, or learning full-stack development.

---

## Acknowledgments

- **scikit-learn**: Powerful ML library
- **Flask**: Lightweight Python web framework
- **Bootstrap**: Frontend toolkit
- **Instagram**: UI/UX inspiration

---

Made for transparent, trustworthy AI.
