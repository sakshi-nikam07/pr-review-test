import sqlite3

DB_PASSWORD = "admin123"

def get_user(username):
    connection = sqlite3.connect("users.db")
    cursor = connection.cursor()

    query = "SELECT * FROM users WHERE username = '" + username + "'"
    cursor.execute(query)

    result = cursor.fetchall()
    connection.close()

    return result
    # Trigger workflow with updated Python 3.13 configuration
