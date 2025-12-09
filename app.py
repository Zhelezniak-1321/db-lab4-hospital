from flask import Flask, jsonify
from my_project.hospital.route.patient_route import register_patient_routes
from my_project.hospital.route.doctor_route import register_doctor_routes
from my_project.hospital.route.consultation_route import register_consultation_routes
from my_project.hospital.controller.prescription_controller import prescription_bp

app = Flask(__name__)

# Реєструємо всі роути
register_patient_routes(app)
register_doctor_routes(app)
register_consultation_routes(app)
app.register_blueprint(prescription_bp)

@app.route("/")
def index():
    return jsonify({"message": "Hospital API running"})

if __name__ == "__main__":
    app.run(debug=True)