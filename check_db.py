import sqlite3

conn = sqlite3.connect("database/database.db")
cursor = conn.cursor()

cursor.execute("SELECT * FROM courses")

courses = cursor.fetchall()

for course in courses:
    print(course)

conn.close()