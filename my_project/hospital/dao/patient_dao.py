from my_project.utils.db_connection import get_db_connection

def get_all_patients():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM Patients ORDER BY patient_id")
    rows = cursor.fetchall()
    cursor.close()
    conn.close()
    return rows

def get_patient_by_id(patient_id):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM Patients WHERE patient_id=%s", (patient_id,))
    row = cursor.fetchone()
    cursor.close()
    conn.close()
    return row

def create_patient(hospital_id, full_name, gender, birth_date, email, phone):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        """
        INSERT INTO Patients (hospital_id, full_name, gender, birth_date, email, phone)
        VALUES (%s, %s, %s, %s, %s, %s)
        """,
        (hospital_id, full_name, gender, birth_date, email, phone),
    )
    conn.commit()
    new_id = cursor.lastrowid
    cursor.close()
    conn.close()
    return new_id

def update_patient(patient_id, hospital_id, full_name, gender, birth_date, email, phone):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        """
        UPDATE Patients
        SET hospital_id=%s, full_name=%s, gender=%s, birth_date=%s, email=%s, phone=%s
        WHERE patient_id=%s
        """,
        (hospital_id, full_name, gender, birth_date, email, phone, patient_id),
    )
    conn.commit()
    cursor.close()
    conn.close()

def delete_patient(patient_id):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM Patients WHERE patient_id=%s", (patient_id,))
    conn.commit()
    cursor.close()
    conn.close()