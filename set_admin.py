from app import app, db, User

with app.app_context():
    username = 'admin'
    user = User.query.filter_by(username=username).first()
    if not user:
        print('No user named admin found')
    else:
        user.set_password('adminpass')
        user.is_admin = True
        db.session.commit()
        print(f'Updated {user.username}: is_admin={user.is_admin}')
