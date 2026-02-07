from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_jwt_extended import JWTManager
from flask_cors import CORS

# These are created here (outside the function) so that other files can import them.
# For example, models will do `from app import db` to access the database.
db = SQLAlchemy()
migrate = Migrate()
jwt = JWTManager()


def create_app():
    """
    App Factory Pattern:
    Instead of creating the Flask app at the top level of a module, we wrap it
    in a function. This lets us:
    1. Create multiple app instances with different configs (dev vs test vs prod)
    2. Avoid circular import issues (a common Python problem)
    3. Follow Flask's recommended best practice
    """
    app = Flask(__name__)

    # Load all our settings from config.py
    app.config.from_object("app.config.Config")

    # Initialize extensions with this specific app instance
    # Each extension "attaches" itself to the app
    db.init_app(app)
    migrate.init_app(app, db)
    jwt.init_app(app)

    # CORS = Cross-Origin Resource Sharing
    # By default, browsers block requests from one domain to another (security).
    # Since React runs on port 5173 and Flask on port 5000, the browser would
    # block React's API calls without this. CORS tells the browser "it's OK,
    # I trust requests from this other origin."
    CORS(app)

    # Create database tables automatically if they don't exist
    with app.app_context():
        from app.models import User, Dog, AdoptionApplication, Notification
        db.create_all()

    # Import and register route blueprints
    # Blueprints are Flask's way of organizing routes into separate files
    # instead of putting everything in one giant file.
    from app.routes.auth import auth_bp
    from app.routes.dogs import dogs_bp
    from app.routes.adoptions import adoptions_bp
    from app.routes.notifications import notifications_bp

    app.register_blueprint(auth_bp, url_prefix="/api/auth")
    app.register_blueprint(dogs_bp, url_prefix="/api/dogs")
    app.register_blueprint(adoptions_bp, url_prefix="/api/adoptions")
    app.register_blueprint(notifications_bp, url_prefix="/api/notifications")

    return app
