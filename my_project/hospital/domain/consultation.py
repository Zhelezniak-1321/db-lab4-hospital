class Consultation:
    def __init__(self, consultation_id, doctor_id, patient_id, consultation_date, diagnosis, notes):
        self.consultation_id = consultation_id
        self.doctor_id = doctor_id
        self.patient_id = patient_id
        self.consultation_date = consultation_date
        self.diagnosis = diagnosis
        self.notes = notes

    def to_dict(self):
        return {
            "consultation_id": self.consultation_id,
            "doctor_id": self.doctor_id,
            "patient_id": self.patient_id,
            "consultation_date": str(self.consultation_date),
            "diagnosis": self.diagnosis,
            "notes": self.notes
        }