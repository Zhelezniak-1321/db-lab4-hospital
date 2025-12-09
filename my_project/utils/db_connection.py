import mysql.connector
from mysql.connector import Error

def get_db_connection():
    try:
        conn = mysql.connector.connect(
            host="localhost",
            user="root",         
            password="Sasha2007@Zh",  
            database="lungs_hospital"
        )
        return conn
    except Error as e:
        print("DB connection error:", e)
        return None