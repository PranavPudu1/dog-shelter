from app import db
from datetime import datetime, timezone


class AdoptionApplication(db.Model):
    __tablename__ = "adoption_applications"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    dog_id = db.Column(db.Integer, db.ForeignKey("dogs.id"), nullable=False)
    status = db.Column(db.String(20), default="pending")  # 'pending', 'approved', 'rejected'
    message = db.Column(db.Text, nullable=False)           # Why they want to adopt
    living_situation = db.Column(db.Text)
    experience = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))
    updated_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc),
                           onupdate=lambda: datetime.now(timezone.utc))

    def to_dict(self):
        return {
            "id": self.id,
            "user_id": self.user_id,
            "dog_id": self.dog_id,
            "dog": self.dog.to_dict() if self.dog else None,
            "user": self.user.to_dict() if self.user else None,
            "status": self.status,
            "message": self.message,
            "living_situation": self.living_situation,
            "experience": self.experience,
            "created_at": self.created_at.isoformat(),
            "updated_at": self.updated_at.isoformat(),
        }
