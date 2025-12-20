from app import app, db, User

with app.app_context():
    username = 'admin'
    email = 'admin@example.com'
    pwd = 'adminpass'
    existing = User.query.filter_by(username=username).first()
    if existing:
        print(f'Admin user already exists: {username}')
    else:
        user = User(username=username, email=email, is_admin=True)
        user.set_password(pwd)
        db.session.add(user)
        db.session.commit()
        print(f'Created admin user: {username} / {pwd}')
