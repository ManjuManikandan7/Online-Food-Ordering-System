import mysql.connector

# Connect to MySQL
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Manju107@",          # Enter your MySQL password here (leave "" if no password)
    database="food_ordering"
)

# Create a cursor object
cursor = db.cursor()

# Function to execute SELECT queries
def fetch_data(query, values=None):
    if values:
        cursor.execute(query, values)
    else:
        cursor.execute(query)
    return cursor.fetchall()

# Function to execute INSERT, UPDATE, DELETE queries
def execute_query(query, values=None):
    if values:
        cursor.execute(query, values)
    else:
        cursor.execute(query)
    db.commit()