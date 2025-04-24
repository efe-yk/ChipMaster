from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_mail import Mail
from app.config import Config
from app.logger import setup_logger

import pymysql
pymysql.install_as_MySQLdb()

db = SQLAlchemy()
mail = Mail()

def create_app():
    app = Flask(__name__, template_folder='../templates')
    app.config.from_object(Config)
    db.init_app(app)
    mail.init_app(app)
    
    # Set up logging
    setup_logger(app)
    
    from app.routes import main
    app.register_blueprint(main)
    return app