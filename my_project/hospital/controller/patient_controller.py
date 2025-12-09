from flask import Blueprint, jsonify, request
from my_project.hospital.service import patient_service

patient_bp = Blueprint("patient_bp", __name__)

@patient_bp.route("/api/patients", methods=["GET"])
def get_all():
    return jsonify(patient_service.list_patients())

@patient_bp.route("/api/patients/<int:patient_id>", methods=["GET"])
def get_one(patient_id):
    patient = patient_service.get_patient(patient_id)
    if not patient:
        return jsonify({"error": "Patient not found"}), 404
    return jsonify(patient)

@patient_bp.route("/api/patients", methods=["POST"])
def create():
    data = request.json
    try:
        created = patient_service.create_patient(data)
        return jsonify(created), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 400

@patient_bp.route("/api/patients/<int:patient_id>", methods=["PUT"])
def update(patient_id):
    data = request.json
    updated = patient_service.update_patient(patient_id, data)
    if not updated:
        return jsonify({"error": "Patient not found"}), 404
    return jsonify(updated)

@patient_bp.route("/api/patients/<int:patient_id>", methods=["DELETE"])
def delete(patient_id):
    patient_service.delete_patient(patient_id)
    return jsonify({"message": "Patient deleted"})