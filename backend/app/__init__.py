from flask import Flask
from flask_cors import CORS
from pymongo import MongoClient
from dotenv import load_dotenv
import os
import certifi

def create_app():
    load_dotenv()
    app = Flask(__name__)
    CORS(app)

    mongo_uri = os.getenv("MONGO_URI")
    if not mongo_uri:
        raise RuntimeError("MONGO_URI не найден в .env")

    # Используем certifi для TLS
    mongo_client = MongoClient(mongo_uri, tlsCAFile=certifi.where())

    try:
        mongo_client.admin.command('ping')
        print("Pinged your deployment. You successfully connected to MongoDB!")
    except Exception as e:
        print("MongoDB connection error:", e)

    try:
        db = mongo_client.get_database()
    except Exception as e:
        raise RuntimeError("Ошибка получения базы данных из URI: " + str(e))

    app.config['db'] = db

    # Регистрация blueprint'ов
    from app.routes.auth import auth_bp
    app.register_blueprint(auth_bp, url_prefix='/api/auth')

    from app.routes.progress import progress_bp
    app.register_blueprint(progress_bp, url_prefix='/api')

    return app
