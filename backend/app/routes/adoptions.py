from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app import db
from app.models.adoption import AdoptionApplication
from app.models.dog import Dog
from app.models.user import User
from app.models.notification import Notification

adoptions_bp = Blueprint("adoptions", __name__)


@adoptions_bp.route("/", methods=["POST"])
@jwt_required()
def submit_application():
    user_id = int(get_jwt_identity())
    data = request.get_json()

    dog = Dog.query.get_or_404(data["dog_id"])
    if dog.status != "available":
        return jsonify({"error": "Dog is not available for adoption"}), 400

    application = AdoptionApplication(
        user_id=user_id,
        dog_id=data["dog_id"],
        message=data["message"],
        living_situation=data.get("living_situation"),
        experience=data.get("experience"),
    )
    dog.status = "pending"
    db.session.add(application)
    db.session.commit()
    return jsonify(application.to_dict()), 201


@adoptions_bp.route("/", methods=["GET"])
@jwt_required()
def get_my_applications():
    user_id = int(get_jwt_identity())
    apps = AdoptionApplication.query.filter_by(user_id=user_id).order_by(AdoptionApplication.created_at.desc()).all()
    return jsonify([a.to_dict() for a in apps])


@adoptions_bp.route("/all", methods=["GET"])
@jwt_required()
def get_all_applications():
    user = User.query.get(int(get_jwt_identity()))
    if user.role != "staff":
        return jsonify({"error": "Staff only"}), 403

    apps = AdoptionApplication.query.order_by(AdoptionApplication.created_at.desc()).all()
    return jsonify([a.to_dict() for a in apps])


@adoptions_bp.route("/<int:app_id>", methods=["PUT"])
@jwt_required()
def update_application(app_id):
    user = User.query.get(int(get_jwt_identity()))
    if user.role != "staff":
        return jsonify({"error": "Staff only"}), 403

    application = AdoptionApplication.query.get_or_404(app_id)
    data = request.get_json()
    new_status = data["status"]

    application.status = new_status

    if new_status == "approved":
        application.dog.status = "adopted"
    elif new_status == "rejected":
        application.dog.status = "available"

    # Notify the adopter
    notification = Notification(
        user_id=application.user_id,
        message=f"Your application for {application.dog.name} has been {new_status}.",
        type="application_update",
    )
    db.session.add(notification)
    db.session.commit()
    return jsonify(application.to_dict())
