from my_project.hospital.controller.doctor_controller import doctor_bp

def register_doctor_routes(app):
    app.register_blueprint(doctor_bp)