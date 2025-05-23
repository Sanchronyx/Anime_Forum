import os
from dotenv import load_dotenv

load_dotenv()

SQLALCHEMY_DATABASE_URI = 'postgresql://forum_user:forum_password@localhost/anime_forum'
SECRET_KEY = '7f99efa16e71b038710cca96e1ec18a6df718d85649d7d330427f042da2c328c'


