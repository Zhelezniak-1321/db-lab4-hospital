from my_project.hospital.controller.consultation_controller import consultation_bp

def register_consultation_routes(app):
    app.register_blueprint(consultation_bp)