import streamlit as st
from database.db import get_connection

st.set_page_config(
    page_title="Enrolled Courses",
    page_icon="🎓"
)

st.title("🎓 My Enrolled Courses")

if not st.session_state.get("logged_in"):

    st.warning("Please Login First")
    st.stop()

conn = get_connection()
cursor = conn.cursor()

cursor.execute(
    """
    SELECT courses.title,
           courses.category,
           enrollments.progress

    FROM enrollments

    JOIN courses
    ON courses.id = enrollments.course_id

    WHERE enrollments.user_id = ?
    """,
    (
        st.session_state["user_id"],
    )
)

courses = cursor.fetchall()

conn.close()

if len(courses) == 0:

    st.info("No Enrollments Found")

else:

    for course in courses:

        st.subheader(course["title"])

        st.write(
            f"Category: {course['category']}"
        )

        st.write(
            f"Progress: {course['progress']}%"
        )

        st.progress(
            course["progress"] / 100
        )

        st.divider()