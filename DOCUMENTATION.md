#  Voter Prediction System  Complete Project Documentation

## Table of Contents
1. [Project Overview](#project-overview)
2. [Quick Start](#quick-start)
3. [Architecture](#architecture)
4. [Design System](#design-system)
5. [Development Guide](#development-guide)
6. [Deployment](#deployment)
7. [Troubleshooting](#troubleshooting)
8. [Contributing](#contributing)

---

## Project Overview

### What is the Voter Prediction System?

A **full-stack machine learning web application** that predicts voting preferences using demographic and media exposure data. Built with Flask, scikit-learn, and Instagram-inspired UI design.

### Key Statistics
- **Lines of Code**: ~500 (backend) + ~1500 (frontend)
- **Technologies**: 6 major dependencies
- **Features**: 8 core endpoints, 8 templates, 1 ML model
- **Time to Setup**: ~5 minutes
- **Database**: SQLite, auto-generated on first run

### Project Goals
 Demonstrate full-stack development (backend + frontend + ML)  
 Implement production-ready authentication system  
 Create intuitive UI for complex ML concepts  
 Provide comprehensive audit/compliance features  
 Showcase modern design (Instagram-inspired)  

### Digital Electoral Planning and Voter Behavior Analytics System

Public Administration contribution by **Lindah Cherono (Cheronolindah5@gmail.com)**.

This project can be used as a decision-support system for public administration work in electoral planning, policy analysis, and governance controls. In the current implementation, the system focuses on **voting preference prediction** and **administrative oversight** (access control, audit logging, standardized workflows) rather than official election results.

#### Public Administration outcomes (as implemented)

- Supported electoral planning and management by providing a data-informed system for analyzing voter behavior indicators and preference patterns from structured datasets.
- Enhanced evidence-based policy formulation by producing model performance summaries (accuracy, confusion matrix, classification report) that inform how reliable the evidence is before it is used for strategy.
- Strengthened transparency and accountability through structured data management (CSV ingestion and validation), audit trails (admin logs), and standardized administrative procedures (role-based access).
- Facilitated strategic resource allocation by enabling segmentation by demographic/media exposure variables (as present in the training CSV) to guide outreach planning assumptions.
- Promoted good governance principles by improving consistency, reliability checks, and accessibility of analytical outputs for institutional decision-makers.
- Enabled performance monitoring and evaluation using measurable indicators already exposed in the system (model accuracy, sample size, classification metrics) and a documented process for periodic review.
- Improved administrative efficiency by streamlining upload, validation, retraining, and reporting steps into a single administrative workflow.
- Supported stakeholder coordination by centralizing the operational interface for administrators (user management, model updates, monitoring, and logs).
- Contributed to institutional risk assessment by making data quality issues and model limitations visible (validation errors, feature mismatch errors, monitoring outputs).
- Advanced digital governance and public sector modernization by integrating structured information management into electoral administration routines.

#### Alignment map: Lindah's work to system functions

| Public Administration objective | How the system supports it today | Where in the system |
|---|---|---|
| Electoral planning and management | Uses structured datasets to retrain and operationalize a voter-preference model for scenario exploration and planning assumptions | Admin workflow: `/admin` and `/admin/upload_csv` |
| Evidence-based policy formulation | Produces measurable model performance outputs so policy briefs reference validated evidence | Model monitoring: `/admin/monitor` |
| Transparency and accountability | Records administrative actions and prediction requests, creating an auditable trail of activity | Audit logs: `/admin/logs` and `Log` table |
| Standardized reporting procedures | Enforces required CSV schema and standard feature names to avoid ad-hoc reporting and inconsistent indicators | CSV validation in `/admin/upload_csv` |
| Institutional preparedness and oversight | Controls administrator capabilities via role-based access, reducing unauthorized changes and supporting governance controls | `admin_required` decorator; user roles in `User.is_admin` |
| Stakeholder coordination | Centralizes data updates, monitoring, and access management in one interface | Admin hub: `/admin`, `/admin/users`, `/admin/monitor`, `/admin/logs` |
| Administrative efficiency | Reduces manual handling by automating ingestion, encoding, training, saving, and reuse of the model/encoders | `decision_tree_model.pkl`, `encoders.pkl` created by `/admin/upload_csv` |
| Performance monitoring and evaluation | Tracks measurable indicators (accuracy, confusion matrix, classification report) and ties them to the current dataset size | `/admin/monitor` metrics panel |

#### Recommended Public Administration workflow (practical use)

1. Establish governance controls: create admin accounts and restrict model retraining to authorized staff only.
2. Define standardized indicators: keep a stable CSV schema (the required columns) and document what each feature means in public administration terms.
3. Update datasets periodically: upload updated CSV data through the admin panel to retrain the model in a controlled way.
4. Validate evidence quality: review monitoring outputs before using insights in policy briefs, civic engagement plans, or operational planning documents.
5. Maintain accountability: review the audit logs as part of compliance checks and post-activity reviews.

---

## Quick Start

### Installation (5 minutes)

```bash
# 1. Clone repository
git clone <url>
cd Votes-predicting-model-based-on-Social-Media-Usage-SMU-

# 2. Create virtual environment
python -m venv .venv
.venv\Scripts\activate  # Windows
# or: source .venv/bin/activate  # macOS/Linux

# 3. Install dependencies
pip install -r requirements.txt

# 4. Create admin user (optional)
python create_admin.py
# Username: admin
# Password: adminpass

# 5. Run application
python app.py

# 6. Open browser
# Visit: http://localhost:5000
```

### First Predictions (2 minutes)

1. **Login** with admin credentials
2. **Navigate** to `/admin`
3. **Upload** training CSV with columns: Age, Gender, Location Type, Education, Media Source, Sentiment Score, Voting Preference
4. **Wait** for model retraining (~10 seconds)
5. **Navigate** to `/predict`
6. **Generate** first prediction

---

## Architecture

### System Components

```
┌─────────────────────────────────────────────────────┐
│                   PRESENTATION LAYER                 │
│  ├─ Login/Register (authentication UI)               │
│  ├─ Dashboard (main hub)                             │
│  ├─ Predict (ML interface)                           │
│  └─ Admin (management tools)                         │
└──────────────────┬──────────────────────────────────┘
                   │
┌──────────────────▼──────────────────────────────────┐
│                   APPLICATION LAYER                  │
│  ├─ Flask routes and handlers                        │
│  ├─ Authentication & session management              │
│  ├─ ML model integration                             │
│  ├─ File upload validation                           │
│  └─ Audit logging                                    │
└──────────────────┬──────────────────────────────────┘
                   │
        ┌──────────┼──────────┐
        │          │          │
   ┌────▼──┐   ┌───▼───┐   ┌─▼────────┐
   │SQLite │   │DecisionTree│ LabelEncoder │
   │ Users │   │  Model    │  Instances   │
   │ Logs  │   │ (pkl)     │  (pkl)       │
   └───────┘   └───────┘   └────────────┘
```

### Data Flow: Making a Prediction

```
User enters form data
        ↓
Form validation (browser)
        ↓
POST /predict (Flask)
        ↓
Load encoders.pkl
        ↓
Encode categorical features
        ↓
Forward to decision_tree_model.pkl
        ↓
Get prediction
        ↓
Log to database
        ↓
Display result (glowing card)
```

### Data Flow: Retraining Model

```
Admin uploads CSV
        ↓
Validate columns exist
        ↓
Load data into pandas DataFrame
        ↓
Train LabelEncoders for each categorical column
        ↓
Split data (train/test)
        ↓
Train DecisionTreeClassifier(entropy, random_state=62)
        ↓
Save model → decision_tree_model.pkl
        ↓
Save encoders → encoders.pkl
        ↓
Flash success message
```

---

## Design System

### Color Palette

```
Primary Dark:    #0f1419  RGB(15, 20, 25)      Main background
Secondary Dark:  #1a1f2e  RGB(26, 31, 46)      Elevated surfaces
Accent Blue:     #2563eb  RGB(37, 99, 235)     Primary actions
Accent Teal:     #0891b2  RGB(8, 145, 178)     Data & success
Accent Amber:    #d97706  RGB(217, 119, 6)     Warnings
Text Primary:    #f0f4f8  RGB(240, 244, 248)   Main text
Text Secondary:  #a8b4c4  RGB(168, 180, 196)   Helper text
```

### Component Library

**Glass Panels**: Frosted glass effect with backdrop blur  
**Badges**: Context-aware role/status indicators  
**Buttons**: Primary (blue gradient), Secondary (light overlay), Outline (transparent)  
**Forms**: Dark inputs with teal focus states  
**Tables**: Modern design with hover feedback  
**Alerts**: Left-border color-coded (blue/teal/amber/red)  

### Typography

- **H1-H6**: Font size 2.5rem → 1rem, weight 600
- **Body**: 1rem, weight 400, line-height 1.6
- **Section Headers**: Uppercase with letter-spacing 0.5-1px
- **Font Stack**: System fonts (-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto)

### Animations

| Animation | Duration | Purpose |
|-----------|----------|---------|
| `fadeIn` | 600ms | Page/component entrance |
| `slideDown` | 300ms | Alert notification appearance |
| `glowPulse` | 3s infinite | Prediction result emphasis |
| `float` | 3s infinite | Feature icon floating |
| `pulse` | 2s infinite | Status badge pulsing |
| `spin` | 600ms | Loading spinner |
| `ripple` | 600ms | Button click feedback |

---

## Development Guide

### Project Structure

```
project_root/
├── app.py                       Main Flask application (478 lines)
├── requirements.txt             Python dependencies
├── create_admin.py              Admin user creation script
├── decision_tree_model.pkl      Trained ML model (generated)
├── encoders.pkl                 Categorical encoders (generated)
├── votes_model.db               SQLite database (generated)
├── SOCIALS.csv                  Training data (upload via UI)
│
├── static/
│   └── css/
│       └── main.css            Global styles (364 lines)
│
├── templates/
│   ├── login.html              Authentication entry
│   ├── register.html           User registration
│   ├── dashboard.html          Main hub (113 lines)
│   ├── predict.html            Prediction form (196 lines)
│   ├── admin.html              Admin dashboard (156 lines)
│   ├── admin_users.html        User management (185 lines)
│   ├── admin_logs.html         Audit logs (128 lines)
│   └── admin_monitor.html      Model metrics (148 lines)
│
├── Documentation/
│   ├── README.md               Quick start & overview
│   ├── DESIGN_SYSTEM.md        Component library
│   ├── DESIGN_CASE_STUDY.md    UI/UX case study
│   ├── MICRO_INTERACTIONS.md   Animation guide
│   └── DOCUMENTATION.md        This file
│
└── instance/
    └── votes_model.db          Auto-created SQLite database
```

### Code Organization

#### `app.py` Structure
```python
# ======= CONFIGURATION =======
app = Flask(__name__)
db = SQLAlchemy(app)
login_manager = LoginManager()

# ======= DATABASE MODELS =======
class User(UserMixin, db.Model)
class Log(db.Model)

# ======= AUTHENTICATION ROUTES =======
@app.route('/login')
@app.route('/register')
@app.route('/logout')

# ======= USER ROUTES =======
@app.route('/dashboard')
@app.route('/predict')

# ======= ADMIN ROUTES =======
@app.route('/admin')
@app.route('/admin/users')
@app.route('/admin/logs')
@app.route('/admin/monitor')
@app.route('/admin/upload_csv')

# ======= ML INTEGRATION =======
model = joblib.load('decision_tree_model.pkl')
encoders = joblib.load('encoders.pkl')
```

### Adding New Features

#### Example: Add Export Predictions
```python
# Step 1: Add route in app.py
@app.route('/export_predictions', methods=['GET'])
@login_required
def export_predictions():
    logs = Log.query.filter_by(user_id=current_user.id).all()
    csv = StringIO()
    writer = csv.writer(csv)
    writer.writerow(['Time', 'Action'])
    for log in logs:
        writer.writerow([log.timestamp, log.action])
    response = make_response(csv.getvalue())
    response.headers['Content-Disposition'] = 'attachment; filename=predictions.csv'
    return response

# Step 2: Add link in template
<a href="{{ url_for('export_predictions') }}" class="btn btn-secondary">
   Export My Predictions
</a>

# Step 3: Test
# 1. Login as user
# 2. Click export button
# 3. Verify CSV downloads with prediction history
```

### Testing Locally

#### Unit Tests (example)
```python
import unittest
from app import app, db

class TestPredictionAPI(unittest.TestCase):
    def setUp(self):
        app.config['TESTING'] = True
        self.client = app.test_client()
        
    def test_login_page_loads(self):
        response = self.client.get('/login')
        self.assertEqual(response.status_code, 200)
        
    def test_invalid_login(self):
        response = self.client.post('/login', data={
            'username': 'wrong',
            'password': 'wrong'
        })
        self.assertEqual(response.status_code, 401)

if __name__ == '__main__':
    unittest.main()
```

#### Manual Testing Checklist
- [ ] Register new user
- [ ] Login/logout flow
- [ ] Make prediction with valid data
- [ ] Make prediction with invalid data (test validation)
- [ ] Admin user management (promote, demote, delete)
- [ ] CSV upload (valid and invalid files)
- [ ] Model metrics display
- [ ] Audit logs generation
- [ ] Responsive on mobile (375px, 768px, 1920px widths)

---

## Deployment

### Local Testing
```bash
python app.py
# Access at http://localhost:5000
```

### Production Setup (Ubuntu/Linux)

#### 1. Install System Dependencies
```bash
sudo apt update
sudo apt install python3 python3-pip python3-venv nginx
```

#### 2. Clone and Setup
```bash
git clone <url> /var/www/voter-prediction
cd /var/www/voter-prediction
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

#### 3. Create Systemd Service
```bash
sudo nano /etc/systemd/system/voter-prediction.service

[Unit]
Description=Voter Prediction System
After=network.target

[Service]
User=www-data
WorkingDirectory=/var/www/voter-prediction
ExecStart=/var/www/voter-prediction/venv/bin/python app.py
Restart=always

[Install]
WantedBy=multi-user.target
```

#### 4. Start Service
```bash
sudo systemctl daemon-reload
sudo systemctl enable voter-prediction
sudo systemctl start voter-prediction
```

#### 5. Configure Nginx Reverse Proxy
```nginx
server {
    listen 80;
    server_name your-domain.com;

    location / {
        proxy_pass http://127.0.0.1:5000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
    
    location /static/ {
        alias /var/www/voter-prediction/static/;
    }
}
```

#### 6. Enable SSL (Let's Encrypt)
```bash
sudo apt install certbot python3-certbot-nginx
sudo certbot --nginx -d your-domain.com
```

### Docker Deployment (Optional)

```dockerfile
FROM python:3.9-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

ENV FLASK_APP=app.py
ENV FLASK_ENV=production

EXPOSE 5000
CMD ["python", "app.py"]
```

```bash
docker build -t voter-prediction .
docker run -p 5000:5000 voter-prediction
```

---

## Troubleshooting

### Issue: "ImportError: No module named 'flask'"

**Solution**:
```bash
source .venv/bin/activate  # Activate virtual environment
pip install -r requirements.txt
```

### Issue: "Database is locked"

**Cause**: SQLite doesn't handle concurrent writes well

**Solution**:
```python
# Option 1: Use single app instance
# Option 2: Upgrade to PostgreSQL
# Option 3: Add retry logic
import time
from sqlalchemy import event
from sqlalchemy.pool import Pool

@event.listens_for(Pool, "connect")
def set_sqlite_pragma(dbapi_conn, connection_record):
    cursor = dbapi_conn.cursor()
    cursor.execute("PRAGMA journal_mode=WAL")  # Write-Ahead Logging
    cursor.close()
```

### Issue: "Feature names don't match during prediction"

**Cause**: CSV has extra columns not in training set

**Solution**: Upload CSV with exactly these columns:
```
Age, Gender, Location Type, Education, Media Source, Sentiment Score, Voting Preference
```

### Issue: "Model predictions are always the same"

**Cause**: Model not trained on diverse data

**Solution**:
1. Collect more training data (100+ samples minimum)
2. Ensure features vary (not all same values)
3. Verify target column has multiple classes
4. Re-upload and retrain via admin panel

### Issue: Page loads slowly on first visit

**Cause**: Model loading (joblib.load) takes time

**Solution**:
```python
# Pre-load model at startup instead of per-request
import atexit

model = None
encoders = None

def load_models():
    global model, encoders
    if os.path.exists('decision_tree_model.pkl'):
        model = joblib.load('decision_tree_model.pkl')
        encoders = joblib.load('encoders.pkl')

# Load on app startup
with app.app_context():
    load_models()

atexit.register(lambda: None)  # Cleanup on shutdown
```

---

## Contributing

### Code Style

```python
#  Good: Clear variable names, comments
def make_prediction(age, gender, location):
    """Generate prediction with encoded features."""
    features = encode_features(age, gender, location)
    prediction = model.predict(features)
    return prediction

#  Bad: Unclear naming, no comments
def f(a, g, l):
    x = [a, g, l]
    return m.predict(x)
```

### HTML/CSS Guidelines

```html
<!--  Good: Semantic tags, clear classes -->
<form class="glass-panel">
  <label for="age-input">Age</label>
  <input id="age-input" type="number" class="form-control">
</form>

<!--  Bad: Generic divs, vague classes -->
<div class="container">
  <div class="box">
    <div class="item">Age</div>
    <input type="number">
  </div>
</div>
```

### PR Checklist
- [ ] Code follows project style
- [ ] All tests passing
- [ ] New tests added for new features
- [ ] Documentation updated
- [ ] No breaking changes
- [ ] Responsive design tested
- [ ] Accessibility reviewed (WCAG AA)
- [ ] Performance acceptable (< 1.5s load)

---

## Performance Optimization

### Database Queries
```python
#  Efficient: Select only needed columns
users = db.session.query(User.id, User.username).all()

#  Inefficient: Load entire objects
users = User.query.all()
for user in users:
    print(user.username)  # Triggers individual queries
```

### Template Rendering
```html
<!--  Efficient: Single loop -->
{% for user in users %}
  <tr>
    <td>{{ user.id }}</td>
    <td>{{ user.username }}</td>
  </tr>
{% endfor %}

<!--  Inefficient: Multiple queries in loop -->
{% for user in users %}
  <tr>
    <td>{{ user.get_prediction_count() }}</td>  <!-- DB query per user! -->
  </tr>
{% endfor %}
```

### CSS Optimization
- Use CSS variables for colors (less repetition)
- Combine media queries at bottom of file
- Minify CSS in production
- Remove unused Bootstrap classes

### JavaScript Optimization
- Minimize DOM queries (cache selectors)
- Use event delegation for dynamic elements
- Lazy-load images with loading="lazy"
- Defer non-critical JavaScript

---

## Security Considerations

### SQL Injection Prevention
```python
#  Safe: Use parameterized queries
User.query.filter_by(username=username).first()

#  Unsafe: String concatenation
User.query.filter(f"username = '{username}'").first()
```

### XSS Prevention
```html
<!--  Safe: Flask auto-escapes by default -->
<p>{{ user_input }}</p>

<!--  Unsafe: Manually marking as safe -->
<p>{{ user_input | safe }}</p>
```

### CSRF Protection
```python
#  Good: All forms include CSRF token
<form method="POST">
    {{ csrf_token() }}
    <input type="text" name="username">
</form>

# Configure Flask
app.config['WTF_CSRF_ENABLED'] = True
```

### Password Security
```python
#  Good: Hash and salt
from werkzeug.security import generate_password_hash, check_password_hash

user.password = generate_password_hash(plain_password)
check_password_hash(user.password, plain_password)  # Verify

#  Bad: Plain text
user.password = plain_password
```

---

## Maintenance

### Regular Tasks

**Daily**:
- Monitor error logs
- Check system performance

**Weekly**:
- Backup database: `cp votes_model.db votes_model.db.backup`
- Review audit logs for suspicious activity
- Update dependencies: `pip list --outdated`

**Monthly**:
- Full system backup
- Security updates
- Performance analysis

### Database Maintenance

```bash
# Optimize SQLite
sqlite3 votes_model.db "VACUUM;"
sqlite3 votes_model.db "ANALYZE;"

# Backup
sqlite3 votes_model.db ".dump" > backup.sql

# Restore
sqlite3 votes_model.db < backup.sql
```

---

## Roadmap

### v1.1 (Q1 2026)
- [ ] Light mode toggle
- [ ] Feature importance visualization
- [ ] Advanced error handling
- [ ] Rate limiting

### v1.2 (Q2 2026)
- [ ] REST API layer
- [ ] Mobile app (React Native)
- [ ] Batch predictions
- [ ] Real-time collaboration

### v1.3 (Q3 2026)
- [ ] Custom theming per organization
- [ ] Advanced analytics dashboard
- [ ] Model versioning
- [ ] A/B testing framework

---

## Resources

- **Flask Docs**: https://flask.palletsprojects.com/
- **scikit-learn Docs**: https://scikit-learn.org/
- **Bootstrap 5 Docs**: https://getbootstrap.com/docs/5.1/
- **SQLAlchemy Docs**: https://docs.sqlalchemy.org/

---

## License

MIT License  See LICENSE file

---

## Support

**Questions?** Check [DESIGN_CASE_STUDY.md](DESIGN_CASE_STUDY.md) for design decisions  
**Technical Issues?** See [Troubleshooting](#troubleshooting) section  
**Feature Requests?** Open an issue on GitHub  

---

**Project Complete!**  Welcome to your full-stack voter prediction system.

**Documentation Version**: 1.0  
**Last Updated**: December 2025  
**Maintainer**: Development Team
