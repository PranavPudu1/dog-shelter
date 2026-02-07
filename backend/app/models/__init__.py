# This file makes the models/ directory a Python package.
# We import all models here so Flask-Migrate can detect them
# when generating database migrations.
from app.models.user import User
from app.models.dog import Dog
from app.models.adoption import AdoptionApplication
from app.models.notification import Notification
