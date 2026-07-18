from app import create_app
from models import db

app = create_app()

with app.app_context():
    db.drop_all()
    print("Database tables successfully dropped. The database is now empty.")
