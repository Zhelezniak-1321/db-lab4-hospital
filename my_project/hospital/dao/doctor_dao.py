from my_project.utils.db_connection import get_db_connection

def get_all_doctors():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("""
        SELECT d.doctor_id, d.department_id, dep.name as department_name, 
               d.full_name, d.specialization, d.email, d.phone
        FROM Doctors d
        LEFT JOIN Departments dep ON d.department_id = dep.department_id
        ORDER BY d.doctor_id
    """)
    rows = cursor.fetchall()
    cursor.close()
    conn.close()
    return rows

def get_doctor_by_id(doctor_id):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM Doctors WHERE doctor_id=%s", (doctor_id,))
    row = cursor.fetchone()
    cursor.close()
    conn.close()
    return row

def create_doctor(department_id, full_name, specialization, email, phone):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        """
        INSERT INTO Doctors (department_id, full_name, specialization, email, phone)
        VALUES (%s, %s, %s, %s, %s)
        """,
        (department_id, full_name, specialization, email, phone),
    )
    conn.commit()
    new_id = cursor.lastrowid
    cursor.close()
    conn.close()
    return new_id

def update_doctor(doctor_id, department_id, full_name, specialization, email, phone):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        """
        UPDATE Doctors
        SET department_id=%s, full_name=%s, specialization=%s, email=%s, phone=%s
        WHERE doctor_id=%s
        """,
        (department_id, full_name, specialization, email, phone, doctor_id),
    )
    conn.commit()
    cursor.close()
    conn.close()

def delete_doctor(doctor_id):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM Doctors WHERE doctor_id=%s", (doctor_id,))
    conn.commit()
    cursor.close()
    conn.close()