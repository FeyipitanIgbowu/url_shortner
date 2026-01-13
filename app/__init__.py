from flask import Flask
from flask_cors import CORS
from app.config import Config
from app.db import Database

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    
    CORS(app)

    db = Database()
    try:
        db.init_db()
        print("Database initialized successfully")
    except Exception as e:
        print(f"Failed to initialize database: {e}")

    from app.routes import bp
    app.register_blueprint(bp)

    return app
