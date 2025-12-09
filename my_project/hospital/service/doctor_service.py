from my_project.hospital.dao import doctor_dao

def list_doctors():
    return doctor_dao.get_all_doctors()

def get_doctor(doctor_id):
    return doctor_dao.get_doctor_by_id(doctor_id)

def create_doctor(data):
    doctor_id = doctor_dao.create_doctor(
        data.get('department_id'), 
        data.get('full_name'), 
        data.get('specialization'), 
        data.get('email'), 
        data.get('phone')
    )
    return doctor_dao.get_doctor_by_id(doctor_id)

def update_doctor(doctor_id, data):
    # Спочатку перевіряємо, чи існує
    if not doctor_dao.get_doctor_by_id(doctor_id):
        return None
    doctor_dao.update_doctor(
        doctor_id,
        data.get('department_id'), 
        data.get('full_name'), 
        data.get('specialization'), 
        data.get('email'), 
        data.get('phone')
    )
    return doctor_dao.get_doctor_by_id(doctor_id)

def delete_doctor(doctor_id):
    doctor_dao.delete_doctor(doctor_id)