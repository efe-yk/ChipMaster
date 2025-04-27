import os

class Config:
    SECRET_KEY = 'your-secret-key-here'  # In production, use a secure random key
    
    # MySQL configuration
    MYSQL_HOST = 'localhost'
    MYSQL_USER = 'root'
    MYSQL_PASSWORD = 'Gokosqlzero4141'
    MYSQL_DB = 'store_db'
    
    # Database configuration
    SQLALCHEMY_DATABASE_URI = f'mysql://{MYSQL_USER}:{MYSQL_PASSWORD}@{MYSQL_HOST}/{MYSQL_DB}'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # Flask-Mail Ayarları
    MAIL_SERVER = 'smtp.gmail.com'
    MAIL_PORT = 587
    MAIL_USE_TLS = True
    MAIL_USERNAME = 'chipmasteremail@gmail.com'  # Change this
    MAIL_PASSWORD = 'vqnoplditfqbujje'  # Change this
    MAIL_DEFAULT_SENDER = 'chipmasteremail@gmail.com'
