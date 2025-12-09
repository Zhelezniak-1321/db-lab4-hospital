from flask import Blueprint, jsonify, request
from my_project.hospital.service import prescription_service

prescription_bp = Blueprint("prescription_bp", __name__)

@prescription_bp.route("/api/prescriptions", methods=["GET"])
def get_all():
    return jsonify(prescription_service.list_prescriptions())

@prescription_bp.route("/api/prescriptions/<int:prescription_id>", methods=["GET"])
def get_one(prescription_id):
    res = prescription_service.get_prescription(prescription_id)
    if not res:
        return jsonify({"error": "Prescription not found"}), 404
    return jsonify(res)

@prescription_bp.route("/api/prescriptions", methods=["POST"])
def create():
    data = request.json
    try:
        created = prescription_service.create_prescription(data)
        return jsonify(created), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 400

@prescription_bp.route("/api/prescriptions/<int:prescription_id>", methods=["PUT"])
def update(prescription_id):
    data = request.json
    updated = prescription_service.update_prescription(prescription_id, data)
    if not updated:
        return jsonify({"error": "Prescription not found"}), 404
    return jsonify(updated)

@prescription_bp.route("/api/prescriptions/<int:prescription_id>", methods=["DELETE"])
def delete(prescription_id):
    prescription_service.delete_prescription(prescription_id)
    return jsonify({"message": "Prescription deleted"})