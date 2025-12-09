from my_project.utils.db_connection import get_db_connection

def get_all_prescriptions():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("""
        SELECT p.prescription_id, p.consultation_id, p.medication_id,
               m.name as medication_name, p.dose, p.duration_days
        FROM Prescriptions p
        JOIN Medications m ON p.medication_id = m.medication_id
        ORDER BY p.prescription_id
    """)
    rows = cursor.fetchall()
    cursor.close()
    conn.close()
    return rows

def get_prescription_by_id(prescription_id):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM Prescriptions WHERE prescription_id=%s", (prescription_id,))
    row = cursor.fetchone()
    cursor.close()
    conn.close()
    return row

def create_prescription(consultation_id, medication_id, dose, duration_days):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        """
        INSERT INTO Prescriptions (consultation_id, medication_id, dose, duration_days)
        VALUES (%s, %s, %s, %s)
        """,
        (consultation_id, medication_id, dose, duration_days),
    )
    conn.commit()
    new_id = cursor.lastrowid
    cursor.close()
    conn.close()
    return new_id

def update_prescription(prescription_id, consultation_id, medication_id, dose, duration_days):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        """
        UPDATE Prescriptions
        SET consultation_id=%s, medication_id=%s, dose=%s, duration_days=%s
        WHERE prescription_id=%s
        """,
        (consultation_id, medication_id, dose, duration_days, prescription_id),
    )
    conn.commit()
    cursor.close()
    conn.close()

def delete_prescription(prescription_id):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM Prescriptions WHERE prescription_id=%s", (prescription_id,))
    conn.commit()
    cursor.close()
    conn.close()