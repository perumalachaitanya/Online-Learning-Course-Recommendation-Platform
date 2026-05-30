import streamlit as st
from database.db import get_connection

st.set_page_config(
    page_title="Platform Statistics",
    page_icon="📈"
)

st.title("📈 Platform Statistics")

conn = get_connection()
cursor = conn.cursor()

cursor.execute(
    "SELECT COUNT(*) FROM users"
)
users = cursor.fetchone()[0]

cursor.execute(
    "SELECT COUNT(*) FROM courses"
)
courses = cursor.fetchone()[0]

cursor.execute(
    "SELECT COUNT(*) FROM enrollments"
)
enrollments = cursor.fetchone()[0]

conn.close()

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Users",
        users
    )

with col2:
    st.metric(
        "Courses",
        courses
    )

with col3:
    st.metric(
        "Enrollments",
        enrollments
    )