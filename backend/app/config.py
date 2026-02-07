import os
from datetime import timedelta


class Config:
    # --- Database ---
    # This URL follows the pattern: postgresql://username:password@host:port/database_name
    # "localhost" means PostgreSQL is running on your own machine.
    # We'll create the "dog_shelter" database shortly.
    SQLALCHEMY_DATABASE_URI = os.environ.get(
        "DATABASE_URL", "sqlite:///dog_shelter.db"
    )

    # Disable a Flask-SQLAlchemy feature that tracks every change to objects
    # (uses extra memory for no benefit in our case)
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # --- JWT ---
    # This secret key is used to sign JWT tokens. In production, this MUST be
    # a long random string stored in an environment variable — never hardcoded.
    # For development, this default is fine.
    JWT_SECRET_KEY = os.environ.get("JWT_SECRET_KEY", "dev-secret-change-in-production")

    # Tokens expire after 7 days — the user will need to log in again after that.
    JWT_ACCESS_TOKEN_EXPIRES = timedelta(days=7)
