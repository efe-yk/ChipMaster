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
    from app.blueprints.product_manager import product_manager as product_manager_bp
    app.register_blueprint(product_manager_bp)
    from app.blueprints.sales_manager import sales_manager as sales_manager_bp
    app.register_blueprint(sales_manager_bp)
    return app