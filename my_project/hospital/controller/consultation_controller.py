from flask import Blueprint, jsonify, request
from my_project.hospital.service import consultation_service

consultation_bp = Blueprint("consultation_bp", __name__)

@consultation_bp.route("/api/patients/<int:patient_id>/consultations", methods=["GET"])
def api_get_patient_consultations(patient_id):
    return jsonify(consultation_service.get_consultations_for_patient(patient_id))


@consultation_bp.route("/api/consultations", methods=["GET"])
def get_all():
    return jsonify(consultation_service.list_consultations())

@consultation_bp.route("/api/consultations/<int:consultation_id>", methods=["GET"])
def get_one(consultation_id):
    res = consultation_service.get_consultation(consultation_id)
    if not res:
        return jsonify({"error": "Consultation not found"}), 404
    return jsonify(res)

@consultation_bp.route("/api/consultations", methods=["POST"])
def create():
    data = request.json
    try:
        created = consultation_service.create_consultation(data)
        return jsonify(created), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 400

@consultation_bp.route("/api/consultations/<int:consultation_id>", methods=["PUT"])
def update(consultation_id):
    data = request.json
    updated = consultation_service.update_consultation(consultation_id, data)
    if not updated:
        return jsonify({"error": "Consultation not found"}), 404
    return jsonify(updated)

@consultation_bp.route("/api/consultations/<int:consultation_id>", methods=["DELETE"])
def delete(consultation_id):
    consultation_service.delete_consultation(consultation_id)
    return jsonify({"message": "Consultation deleted"})