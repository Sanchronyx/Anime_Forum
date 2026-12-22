import os
import secrets
from dotenv import load_dotenv

load_dotenv()
SQLALCHEMY_DATABASE_URI = os.getenv("SQLALCHEMY_DATABASE_URI") or "sqlite:///forum.db"
SECRET_KEY = os.getenv("FLASK_KEY") or secrets.token_hex(32)
