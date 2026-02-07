from app import db
from datetime import datetime, timezone


class User(db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(128), nullable=False)
    name = db.Column(db.String(100), nullable=False)
    role = db.Column(db.String(20), nullable=False, default="adopter")  # 'adopter' or 'staff'
    phone = db.Column(db.String(20))
    created_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))

    # Relationships — SQLAlchemy will automatically join these tables for you.
    # "backref" creates a reverse link: given an application, you can do application.user
    applications = db.relationship("AdoptionApplication", backref="user", lazy=True)
    notifications = db.relationship("Notification", backref="user", lazy=True)

    def to_dict(self):
        """Convert to a dictionary for JSON responses (never include password_hash!)"""
        return {
            "id": self.id,
            "email": self.email,
            "name": self.name,
            "role": self.role,
            "phone": self.phone,
            "created_at": self.created_at.isoformat(),
        }
