from app.database.connection import get_db_connection

connection = get_db_connection()

if connection.is_connected():

    print("MySQL Connected Successfully!")

    print("Database:", connection.database)

connection.close()
