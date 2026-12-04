
import mysql.connector
from mysql.connector import Error

try:
    # Connect to MySQL server
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="root"
    )

    if connection.is_connected():
        print("MySQL Connected Successfully!")

        cursor = connection.cursor()

        # Create database
        cursor.execute("CREATE DATABASE IF NOT EXISTS studentdb5")
        print("Database Created Successfully!")

        # Select database
        cursor.execute("USE studentdb5")

        # Create table
        create_table = """CREATE TABLE IF NOT EXISTS Students(
            student_id INT PRIMARY KEY,
            FirstName VARCHAR(50),
            LastName VARCHAR(50),
            Age INT,
            Email VARCHAR(100)
        )"""

        cursor.execute(create_table)
        print("Table Created Successfully!")

        # Insert query
        insert_query = """INSERT INTO Students
        (student_id, FirstName, LastName, Age, Email)
        VALUES (1, 'Aaku', 'Jagtap', 22, 'akankshajagtap@gmail.com')"""

        cursor.execute(insert_query)
        connection.commit()

        print("Record Inserted Successfully!")

except Error as e:
    print("Error Occurred:", e)

finally:
    if 'connection' in locals() and connection.is_connected():
        cursor.close()
        connection.close()
        print("MySQL Connection Closed")
