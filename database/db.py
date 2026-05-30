import sqlite3

DATABASE_NAME = "database/database.db"


def get_connection():
    conn = sqlite3.connect(DATABASE_NAME)
    conn.row_factory = sqlite3.Row
    return conn


def create_tables():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        email TEXT UNIQUE NOT NULL,
        password TEXT NOT NULL,
        skills TEXT,
        interests TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS courses (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        category TEXT NOT NULL,
        skills TEXT,
        description TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS enrollments (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        course_id INTEGER,
        progress INTEGER DEFAULT 0,
        FOREIGN KEY(user_id) REFERENCES users(id),
        FOREIGN KEY(course_id) REFERENCES courses(id)
    )
    """)

    conn.commit()
    conn.close()


def insert_sample_courses():
    conn = get_connection()
    cursor = conn.cursor()

    courses = [
        (
            "AI for Beginners",
            "Artificial Intelligence",
            "Python,AI,Machine Learning",
            "Learn AI fundamentals and machine learning concepts."
        ),
        (
            "Full Stack Web Development",
            "Web Development",
            "HTML,CSS,JavaScript,React",
            "Build complete web applications."
        ),
        (
            "Cyber Security Essentials",
            "Cyber Security",
            "Networking,Security",
            "Learn security principles and ethical hacking basics."
        ),
        (
            "Data Science Masterclass",
            "Data Science",
            "Python,Pandas,Numpy",
            "Analyze and visualize data professionally."
        ),
        (
            "Cloud Computing Fundamentals",
            "Cloud",
            "AWS,Cloud,Docker",
            "Introduction to cloud technologies."
        )
    ]

    cursor.execute("SELECT COUNT(*) FROM courses")
    count = cursor.fetchone()[0]

    if count == 0:
        cursor.executemany(
            """
            INSERT INTO courses
            (title, category, skills, description)
            VALUES (?, ?, ?, ?)
            """,
            courses
        )

    conn.commit()
    conn.close()