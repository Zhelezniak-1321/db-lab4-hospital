from my_project.hospital.dao import patient_dao

def list_patients():
    return patient_dao.get_all_patients()

def get_patient(patient_id):
    return patient_dao.get_patient_by_id(patient_id)

def create_patient(data):
    new_id = patient_dao.create_patient(
        data.get('hospital_id'), 
        data.get('full_name'), 
        data.get('gender'), 
        data.get('birth_date'), 
        data.get('email'), 
        data.get('phone')
    )
    return patient_dao.get_patient_by_id(new_id)

def update_patient(patient_id, data):
    if not patient_dao.get_patient_by_id(patient_id):
        return None
    patient_dao.update_patient(
        patient_id,
        data.get('hospital_id'), 
        data.get('full_name'), 
        data.get('gender'), 
        data.get('birth_date'), 
        data.get('email'), 
        data.get('phone')
    )
    return patient_dao.get_patient_by_id(patient_id)

def delete_patient(patient_id):
    patient_dao.delete_patient(patient_id)