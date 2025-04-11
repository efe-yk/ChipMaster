import os

class Config:
    SECRET_KEY = 'your-secret-key-here'  # In production, use a secure random key
    
<<<<<<< HEAD
    # MySQL configuration
    MYSQL_HOST = 'localhost'
    MYSQL_USER = 'root'
    MYSQL_PASSWORD = '123321'
    MYSQL_DB = 'store_db'
    
    # Database configuration
    SQLALCHEMY_DATABASE_URI = f'mysql://{MYSQL_USER}:{MYSQL_PASSWORD}@{MYSQL_HOST}/{MYSQL_DB}'
=======
    # Database configuration
    SQLALCHEMY_DATABASE_URI = 'mysql+pymysql://root:Surmene2344@localhost/store_db'
>>>>>>> 236d2a3446b01a1fe68dbe25ca8108d59d6e2022
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # Flask-Mail Ayarları
    MAIL_SERVER = 'smtp.gmail.com'
    MAIL_PORT = 587
    MAIL_USE_TLS = True
    MAIL_USERNAME = 'your-email@gmail.com'  # Change this
<<<<<<< HEAD
    MAIL_PASSWORD = 'your-app-password'  # Change this
    MAIL_DEFAULT_SENDER = 'chipmasteremail@gmail.com'
=======
    MAIL_PASSWORD = 'your-app-padatabasssword'  # Change this
    MAIL_DEFAULT_SENDER = 'chipmasteremail@gmail.com'
>>>>>>> 236d2a3446b01a1fe68dbe25ca8108d59d6e2022
