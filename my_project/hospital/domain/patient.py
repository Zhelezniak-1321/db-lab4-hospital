class Patient:
    def __init__(self, patient_id, full_name, gender, birth_date, email, phone):
        self.patient_id = patient_id
        self.full_name = full_name
        self.gender = gender
        self.birth_date = birth_date
        self.email = email
        self.phone = phone

    def to_dict(self):
        return {
            "patient_id": self.patient_id,
            "full_name": self.full_name,
            "gender": self.gender,
            "birth_date": str(self.birth_date),
            "email": self.email,
            "phone": self.phone
        }