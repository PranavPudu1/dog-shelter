from app import db
from datetime import datetime, timezone


class Dog(db.Model):
    __tablename__ = "dogs"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    breed = db.Column(db.String(100), nullable=False)
    age_years = db.Column(db.Integer, default=0)
    age_months = db.Column(db.Integer, default=0)
    gender = db.Column(db.String(10), nullable=False)        # 'male' or 'female'
    size = db.Column(db.String(10), nullable=False)          # 'small', 'medium', 'large'
    description = db.Column(db.Text)
    photo_url = db.Column(db.String(500))
    status = db.Column(db.String(20), default="available")   # 'available', 'pending', 'adopted'
    intake_date = db.Column(db.Date)
    special_needs = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))

    applications = db.relationship("AdoptionApplication", backref="dog", lazy=True)

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "breed": self.breed,
            "age_years": self.age_years,
            "age_months": self.age_months,
            "gender": self.gender,
            "size": self.size,
            "description": self.description,
            "photo_url": self.photo_url,
            "status": self.status,
            "intake_date": self.intake_date.isoformat() if self.intake_date else None,
            "special_needs": self.special_needs,
            "created_at": self.created_at.isoformat(),
        }
