import streamlit as st
from database.db import get_connection

st.set_page_config(
    page_title="Progress Tracking",
    page_icon="📈"
)

st.title("📈 Progress Tracking")

if not st.session_state.get("logged_in"):

    st.warning("Please Login First")
    st.stop()

conn = get_connection()
cursor = conn.cursor()

cursor.execute(
    """
    SELECT
        enrollments.id,
        courses.title,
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

if len(courses) == 0:

    st.info("No Enrolled Courses Found")

else:

    for course in courses:

        st.subheader(course["title"])

        progress = st.slider(
            f"Update Progress - {course['title']}",
            0,
            100,
            course["progress"],
            key=f"slider_{course['id']}"
        )

        st.progress(progress / 100)

        st.write(
            f"Current Progress: {progress}%"
        )

        if st.button(
            f"Save Progress - {course['title']}",
            key=f"save_{course['id']}"
        ):

            cursor.execute(
                """
                UPDATE enrollments
                SET progress = ?
                WHERE id = ?
                """,
                (
                    progress,
                    course["id"]
                )
            )

            conn.commit()

            st.success(
                "Progress Updated Successfully"
            )

        st.divider()

conn.close()