from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app import db
from app.models.dog import Dog
from app.models.user import User

dogs_bp = Blueprint("dogs", __name__)


@dogs_bp.route("/", methods=["GET"])
def list_dogs():
    query = Dog.query

    # Optional filters from query string: /api/dogs?status=available&size=large
    status = request.args.get("status")
    if status:
        query = query.filter_by(status=status)

    size = request.args.get("size")
    if size:
        query = query.filter_by(size=size)

    gender = request.args.get("gender")
    if gender:
        query = query.filter_by(gender=gender)

    dogs = query.order_by(Dog.created_at.desc()).all()
    return jsonify([dog.to_dict() for dog in dogs])


@dogs_bp.route("/<int:dog_id>", methods=["GET"])
def get_dog(dog_id):
    dog = Dog.query.get_or_404(dog_id)
    return jsonify(dog.to_dict())


@dogs_bp.route("/", methods=["POST"])
@jwt_required()
def create_dog():
    user = User.query.get(int(get_jwt_identity()))
    if user.role != "staff":
        return jsonify({"error": "Staff only"}), 403

    data = request.get_json()
    dog = Dog(
        name=data["name"],
        breed=data["breed"],
        age_years=data.get("age_years", 0),
        age_months=data.get("age_months", 0),
        gender=data["gender"],
        size=data["size"],
        description=data.get("description"),
        photo_url=data.get("photo_url"),
        special_needs=data.get("special_needs"),
    )
    db.session.add(dog)
    db.session.commit()
    return jsonify(dog.to_dict()), 201
