from my_project.hospital.dao import consultation_dao

def get_consultations_for_patient(patient_id):
    # Саме цю функцію не міг знайти ваш контролер
    return consultation_dao.get_consultations_by_patient(patient_id)

def get_consultation(consultation_id):
    return consultation_dao.get_consultation_by_id(consultation_id)

def create_consultation(data):
    # Витягуємо дані з словника
    doctor_id = data.get('doctor_id')
    patient_id = data.get('patient_id')
    consultation_date = data.get('consultation_date')
    diagnosis = data.get('diagnosis')
    notes = data.get('notes')
    
    # Викликаємо DAO
    new_id = consultation_dao.create_consultation(
        doctor_id, patient_id, consultation_date, diagnosis, notes
    )
    return consultation_dao.get_consultation_by_id(new_id)

def update_consultation(consultation_id, data):
    # Спочатку перевіряємо, чи існує запис
    if not consultation_dao.get_consultation_by_id(consultation_id):
        return None
        
    consultation_dao.update_consultation(
        consultation_id,
        data.get('doctor_id'), 
        data.get('patient_id'), 
        data.get('consultation_date'), 
        data.get('diagnosis'), 
        data.get('notes')
    )
    return consultation_dao.get_consultation_by_id(consultation_id)

def delete_consultation(consultation_id):
    consultation_dao.delete_consultation(consultation_id)

def list_consultations():
    return consultation_dao.get_all_consultations()