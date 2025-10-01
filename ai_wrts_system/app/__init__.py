from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_login import LoginManager
import os

db = SQLAlchemy()
migrate = Migrate()
login_manager = LoginManager()


def create_app() -> Flask:
    app = Flask(__name__, template_folder=os.path.join(os.path.dirname(__file__), '..', 'templates'), static_folder=os.path.join(os.path.dirname(__file__), '..', 'static'))

    # Load configuration
    from config import Config
    app.config.from_object(Config)

    # Initialize extensions
    db.init_app(app)
    migrate.init_app(app, db)
    login_manager.init_app(app)
    login_manager.login_view = 'auth.login'

    # Import models so that Flask-Migrate can detect them
    with app.app_context():
        from app import models  # noqa: F401

    # Blueprints: import and register here when routes are ready.
    # from app.blueprints.auth.routes import auth_bp
    # app.register_blueprint(auth_bp, url_prefix='/auth')

    # CLI command: init-db -> create all tables directly
    @app.cli.command('init-db')
    def init_db_command():
        """Initialize database by creating all tables (bypasses migrations)."""
        from app.database import init_database
        init_database()
        print('Database initialized (tables created).')

    return app


