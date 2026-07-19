'''
Purpose

This file is used to:
connect to your SQLite database
read stored data
display registered users, notes information

'''

import sqlite3

# Connect to SQLite database file
conn = sqlite3.connect("notes.db")

# Create cursor object to execute SQL queries
cursor = conn.cursor()

# Execute SQL query to fetch all records from users table
cursor.execute("SELECT * FROM users")   # if you want see notes data use : notes db

# Store all fetched records into data variable
data = cursor.fetchall()

# Loop through each row and print user information
for row in data:
    print(row)

# Close database connection
conn.close()