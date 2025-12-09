from my_project.hospital.controller.patient_controller import patient_bp

def register_patient_routes(app):
    app.register_blueprint(patient_bp)