import streamlit as st
from database.db import get_connection

st.set_page_config(
    page_title="Certificates",
    page_icon="🏆"
)

st.title("🏆 Course Certificates")

if not st.session_state.get("logged_in"):

    st.warning("Please Login First")
    st.stop()

conn = get_connection()
cursor = conn.cursor()

cursor.execute(
    """
    SELECT courses.title

    FROM enrollments

    JOIN courses
    ON courses.id = enrollments.course_id

    WHERE enrollments.user_id = ?
    AND enrollments.progress = 100
    """,
    (
        st.session_state["user_id"],
    )
)

completed = cursor.fetchall()

conn.close()

if len(completed) == 0:

    st.info(
        "Complete Courses To Unlock Certificates"
    )

else:

    for course in completed:

        st.success(
            f"🏆 Certificate Earned - {course['title']}"
        )

        st.write(
            f"""
            This certifies that
            {st.session_state['name']}
            has successfully completed
            {course['title']}.
            """
        )