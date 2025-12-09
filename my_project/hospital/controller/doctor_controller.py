from flask import Blueprint, jsonify, request
from my_project.hospital.service import doctor_service

doctor_bp = Blueprint("doctor_bp", __name__)

@doctor_bp.route("/api/doctors", methods=["GET"])
def get_all():
    return jsonify(doctor_service.list_doctors())

@doctor_bp.route("/api/doctors/<int:doctor_id>", methods=["GET"])
def get_one(doctor_id):
    doctor = doctor_service.get_doctor(doctor_id)
    if not doctor:
        return jsonify({"error": "Doctor not found"}), 404
    return jsonify(doctor)

@doctor_bp.route("/api/doctors", methods=["POST"])
def create():
    data = request.json
    try:
        created = doctor_service.create_doctor(data)
        return jsonify(created), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 400

@doctor_bp.route("/api/doctors/<int:doctor_id>", methods=["PUT"])
def update(doctor_id):
    data = request.json
    updated = doctor_service.update_doctor(doctor_id, data)
    if not updated:
        return jsonify({"error": "Doctor not found"}), 404
    return jsonify(updated)

@doctor_bp.route("/api/doctors/<int:doctor_id>", methods=["DELETE"])
def delete(doctor_id):
    doctor_service.delete_doctor(doctor_id)
    return jsonify({"message": "Doctor deleted"})