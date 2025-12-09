from my_project.utils.db_connection import get_db_connection

def get_consultations_by_patient(patient_id):
    # --- ОСЬ ЦІЄЇ ФУНКЦІЇ НЕ ВИСТАЧАЛО ---
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute(
        "SELECT * FROM Consultations WHERE patient_id=%s ORDER BY consultation_date DESC",
        (patient_id,),
    )
    consultations = cursor.fetchall()

    # Підтягуємо ліки для кожної консультації
    for c in consultations:
        cursor.execute(
            """
            SELECT p.prescription_id, m.name as med_name, p.dose, p.duration_days
            FROM Prescriptions p
            JOIN Medications m ON p.medication_id = m.medication_id
            WHERE p.consultation_id=%s
            """,
            (c["consultation_id"],),
        )
        c["prescriptions"] = cursor.fetchall()

    cursor.close()
    conn.close()
    return consultations
    # -------------------------------------

def get_all_consultations():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM Consultations ORDER BY consultation_date DESC")
    rows = cursor.fetchall()
    cursor.close()
    conn.close()
    return rows

def get_consultation_by_id(consultation_id):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM Consultations WHERE consultation_id=%s", (consultation_id,))
    res = cursor.fetchone()
    if res:
        cursor.execute(
            """
            SELECT p.prescription_id, m.name as med_name, p.dose, p.duration_days
            FROM Prescriptions p
            JOIN Medications m ON p.medication_id = m.medication_id
            WHERE p.consultation_id=%s
            """,
            (consultation_id,),
        )
        res["prescriptions"] = cursor.fetchall()
    cursor.close()
    conn.close()
    return res

def create_consultation(doctor_id, patient_id, consultation_date, diagnosis, notes):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        """
        INSERT INTO Consultations (doctor_id, patient_id, consultation_date, diagnosis, notes)
        VALUES (%s, %s, %s, %s, %s)
        """,
        (doctor_id, patient_id, consultation_date, diagnosis, notes),
    )
    conn.commit()
    new_id = cursor.lastrowid
    cursor.close()
    conn.close()
    return new_id

def update_consultation(consultation_id, doctor_id, patient_id, consultation_date, diagnosis, notes):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        """
        UPDATE Consultations
        SET doctor_id=%s, patient_id=%s, consultation_date=%s, diagnosis=%s, notes=%s
        WHERE consultation_id=%s
        """,
        (doctor_id, patient_id, consultation_date, diagnosis, notes, consultation_id),
    )
    conn.commit()
    cursor.close()
    conn.close()

def delete_consultation(consultation_id):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM Consultations WHERE consultation_id=%s", (consultation_id,))
    conn.commit()
    cursor.close()
    conn.close()