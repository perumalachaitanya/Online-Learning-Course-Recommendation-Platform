import streamlit as st
from database.db import get_connection
from data.course_images import COURSE_IMAGES

st.set_page_config(
    page_title="Courses",
    page_icon="📚",
    layout="wide"
)

st.title("📚 Available Courses")

conn = get_connection()
cursor = conn.cursor()

cursor.execute("SELECT COUNT(*) FROM courses")
total_courses = cursor.fetchone()[0]

st.metric(
    "Total Courses",
    total_courses
)

search = st.text_input("Search Course")

cursor.execute("SELECT * FROM courses")
courses = cursor.fetchall()

filtered_courses = []

if search == "":
    filtered_courses = courses
else:
    for course in courses:
        if search.lower() in course["title"].lower():
            filtered_courses.append(course)

if len(filtered_courses) == 0:
    st.warning("No Courses Found")

for course in filtered_courses:

    if course["title"] in COURSE_IMAGES:

        st.image(
            COURSE_IMAGES[course["title"]],
            width=200
        )

    st.subheader(course["title"])

    st.write(
        f"📂 Category: {course['category']}"
    )

    st.write(
        f"🛠 Skills: {course['skills']}"
    )

    st.write(
        f"📝 Description: {course['description']}"
    )

    if st.session_state.get("logged_in"):

        if st.button(
            f"Enroll in {course['title']}",
            key=f"enroll_{course['id']}"
        ):

            user_id = st.session_state["user_id"]

            cursor.execute(
                """
                SELECT *
                FROM enrollments
                WHERE user_id=? AND course_id=?
                """,
                (
                    user_id,
                    course["id"]
                )
            )

            existing = cursor.fetchone()

            if existing:

                st.warning(
                    "Already Enrolled"
                )

            else:

                cursor.execute(
                    """
                    INSERT INTO enrollments
                    (user_id, course_id, progress)
                    VALUES (?, ?, ?)
                    """,
                    (
                        user_id,
                        course["id"],
                        0
                    )
                )

                conn.commit()

                st.success(
                    "Enrollment Successful"
                )

    else:

        st.info(
            "Login to Enroll"
        )

    st.divider()

conn.close()