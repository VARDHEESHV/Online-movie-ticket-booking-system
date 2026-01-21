import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="21Vardheesh*",
        database="ticket_booking"
    )
