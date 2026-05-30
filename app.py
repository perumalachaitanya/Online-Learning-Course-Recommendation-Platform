import streamlit as st
import sqlite3

st.set_page_config(
    page_title="Online Learning Platform",
    page_icon="📚",
    layout="wide"
)

st.title("📚 Online Learning & Course Recommendation Platform")

st.markdown(
    """
    ### Learn Smarter With Personalized Recommendations

    This platform helps learners:

    ✅ Discover Courses

    ✅ Track Progress

    ✅ Get Personalized Recommendations

    ✅ Build Skills Efficiently
    """
)

conn = sqlite3.connect("database/database.db")
cursor = conn.cursor()

cursor.execute("SELECT COUNT(*) FROM courses")
total_courses = cursor.fetchone()[0]

cursor.execute("SELECT COUNT(*) FROM users")
total_users = cursor.fetchone()[0]

conn.close()

col1, col2 = st.columns(2)

with col1:
    st.metric(
        "Available Courses",
        total_courses
    )

with col2:
    st.metric(
        "Registered Learners",
        total_users
    )

st.divider()

st.info(
    "Use the left sidebar to Register, Login, Browse Courses, Track Progress, and View Recommendations."
)