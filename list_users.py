from app import app, db, User

with app.app_context():
    users = User.query.all()
    if not users:
        print('No users found')
    for u in users:
        print(f'id={u.id} username={u.username} email={u.email} is_admin={u.is_admin}')
