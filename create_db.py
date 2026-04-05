<<<<<<< HEAD
from app import app, db

with app.app_context():
    db.create_all()
=======
from app import app, db

with app.app_context():
    db.create_all()
>>>>>>> 37a410d78978d894ce5fc3d680b8d51c99f7945b
    print("Database created successfully!")