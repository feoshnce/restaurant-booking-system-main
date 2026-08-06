"""
Restaurant Booking System - Python Database Client
----------------------------------------------------
Connects to the MySQL database and demonstrates all 5 stored procedures:
GetMaxQuantity, AddBooking, UpdateBooking, ManageBooking, CancelBooking

Requirements:
    pip install mysql-connector-python
"""

import mysql.connector
from mysql.connector import Error

DB_CONFIG = {
    "host": "127.0.0.1",
    "port": 3307,
    "user": "root",
    "password": "YOUR_PASSWORD_HERE",
    "database": "mydb"
}


def get_connection():
    try:
        connection = mysql.connector.connect(**DB_CONFIG)
        if connection.is_connected():
            print("✅ Connected to MySQL database.\n")
        return connection
    except Error as e:
        print(f"❌ Connection failed: {e}")
        raise


def call_procedure(cursor, proc_name, args=None):
    args = args or []
    print(f"--- Calling {proc_name}({', '.join(map(str, args))}) ---")
    cursor.callproc(proc_name, args)

    results = []
    for result in cursor.stored_results():
        rows = result.fetchall()
        results.extend(rows)
        for row in rows:
            print(row)
    print()
    return results


def main():
    connection = get_connection()
    cursor = connection.cursor()

    call_procedure(cursor, "GetMaxQuantity")

    add_result = call_procedure(
        cursor, "AddBooking",
        ["2026-09-10", 14, 1, 2]
    )
    new_booking_id = add_result[0][0] if add_result else None
    print(f"New BookingID captured: {new_booking_id}\n")

    if new_booking_id:
        call_procedure(
            cursor, "UpdateBooking",
            [new_booking_id, "2026-09-15", 20]
        )

    call_procedure(cursor, "ManageBooking", ["2026-10-01", 5, 1, 2])
    call_procedure(cursor, "ManageBooking", ["2026-10-01", 5, 1, 2])

    if new_booking_id:
        call_procedure(cursor, "CancelBooking", [new_booking_id])

    connection.commit()
    cursor.close()
    connection.close()
    print("✅ All procedures executed. Connection closed.")


if __name__ == "__main__":
    main()