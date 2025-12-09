from my_project.hospital.dao import prescription_dao

def list_prescriptions():
    return prescription_dao.get_all_prescriptions()

def get_prescription(prescription_id):
    return prescription_dao.get_prescription_by_id(prescription_id)

def create_prescription(data):
    new_id = prescription_dao.create_prescription(
        data.get('consultation_id'),
        data.get('medication_id'),
        data.get('dose'),
        data.get('duration_days')
    )
    return prescription_dao.get_prescription_by_id(new_id)

def update_prescription(prescription_id, data):
    if not prescription_dao.get_prescription_by_id(prescription_id):
        return None
    prescription_dao.update_prescription(
        prescription_id,
        data.get('consultation_id'),
        data.get('medication_id'),
        data.get('dose'),
        data.get('duration_days')
    )
    return prescription_dao.get_prescription_by_id(prescription_id)

def delete_prescription(prescription_id):
    prescription_dao.delete_prescription(prescription_id)