import pymysql
import dbconfig

# Connect to MySQL
connection = pymysql.connect(
    host='localhost',
    user=dbconfig.db_user,      # should be "root"
    passwd=dbconfig.db_password # your MySQL root password
)

try:
    with connection.cursor() as cursor:
        # Create database
        cursor.execute("CREATE DATABASE IF NOT EXISTS crimemap")

        # Create table inside the database
        sql = """
        CREATE TABLE IF NOT EXISTS crimemap.crimes (
            id INT NOT NULL AUTO_INCREMENT,
            latitude FLOAT(10,6),
            longitude FLOAT(10,6),
            date DATETIME,
            category VARCHAR(50),
            description VARCHAR(1000),
            PRIMARY KEY (id)
        )
        """
        cursor.execute(sql)

    connection.commit()

finally:
    connection.close()

print("Database and table created successfully.")
