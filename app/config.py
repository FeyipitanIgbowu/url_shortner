import os
from dotenv import load_dotenv

basedir = os.path.abspath(os.path.dirname(os.path.dirname(__file__)))
load_dotenv(os.path.join(basedir, '.env'))

class Config:
    DB_HOST = os.getenv("DB_HOST", "localhost")
    DB_NAME = os.getenv("DB_NAME", "url_shortener_db")
    DB_USER = os.getenv("DB_USER", "root")

    DB_PASS = os.getenv("DB_PASS", "")
    DB_PORT = os.getenv("DB_PORT", "3306")
    SECRET_KEY = os.getenv("SECRET_KEY", "dev")

    BASE_DIR = basedir
    DB_PATH = os.getenv("DB_PATH", os.path.join(BASE_DIR, 'urls.db'))
