class Doctor:
    def __init__(self, doctor_id, department_id, full_name, specialization, email, phone):
        self.doctor_id = doctor_id
        self.department_id = department_id
        self.full_name = full_name
        self.specialization = specialization
        self.email = email
        self.phone = phone

    def to_dict(self):
        return {
            "doctor_id": self.doctor_id,
            "department_id": self.department_id,
            "full_name": self.full_name,
            "specialization": self.specialization,
            "email": self.email,
            "phone": self.phone
        }