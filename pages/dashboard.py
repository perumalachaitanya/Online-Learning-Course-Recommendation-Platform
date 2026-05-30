import streamlit as st
from database.db import get_connection
from recommendation.recommender import get_recommendations

st.set_page_config(
    page_title="Dashboard",
    page_icon="📊",
    layout="wide"
)

if not st.session_state.get("logged_in"):

    st.warning("Please Login First")
    st.stop()

st.title("📚 Online Learning Dashboard")

st.success(
    f"Welcome Back, {st.session_state['name']} 👋"
)

conn = get_connection()
cursor = conn.cursor()

user_id = st.session_state["user_id"]

# Total Enrolled
cursor.execute(
    """
    SELECT COUNT(*)
    FROM enrollments
    WHERE user_id = ?
    """,
    (user_id,)
)

total_enrolled = cursor.fetchone()[0]

# Completed
cursor.execute(
    """
    SELECT COUNT(*)
    FROM enrollments
    WHERE user_id = ?
    AND progress = 100
    """,
    (user_id,)
)

completed_courses = cursor.fetchone()[0]

# Average Progress
cursor.execute(
    """
    SELECT AVG(progress)
    FROM enrollments
    WHERE user_id = ?
    """,
    (user_id,)
)

avg_progress = cursor.fetchone()[0]

if avg_progress is None:
    avg_progress = 0

recommendations = get_recommendations(user_id)

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "📖 Enrolled Courses",
        total_enrolled
    )

with col2:
    st.metric(
        "🏆 Completed",
        completed_courses
    )

with col3:
    st.metric(
        "📈 Avg Progress",
        f"{round(avg_progress)}%"
    )

with col4:
    st.metric(
        "🤖 Recommendations",
        len(recommendations)
    )

st.divider()

# Profile Section

left, right = st.columns(2)

with left:

    st.subheader("👤 Learner Profile")

    st.write(
        f"**Name:** {st.session_state['name']}"
    )

    st.write(
        f"**Email:** {st.session_state['email']}"
    )

    st.write(
        f"**Skills:** {st.session_state['skills']}"
    )

    st.write(
        f"**Interests:** {st.session_state['interests']}"
    )

with right:

    st.subheader("🎯 Learning Status")

    st.progress(
        avg_progress / 100
    )

    st.write(
        f"Overall Learning Progress: {round(avg_progress)}%"
    )

st.divider()

# Recommended Courses Preview

st.subheader("🤖 Recommended For You")

if len(recommendations) == 0:

    st.info(
        "No Recommendations Available"
    )

else:

    for item in recommendations[:3]:

        course = item["course"]

        st.write(
            f"✅ {course['title']} | Score: {item['score']}"
        )

st.divider()

# Recent Enrolled Courses

st.subheader("📚 My Courses")

cursor.execute(
    """
    SELECT
        courses.title,
        enrollments.progress

    FROM enrollments

    JOIN courses
    ON courses.id = enrollments.course_id

    WHERE enrollments.user_id = ?
    """,
    (
        user_id,
    )
)

enrolled = cursor.fetchall()

if len(enrolled) == 0:

    st.info(
        "No Courses Enrolled Yet"
    )

else:

    for course in enrolled:

        st.write(
            f"📘 {course['title']}"
        )

        st.progress(
            course["progress"] / 100
        )

        st.write(
            f"Progress: {course['progress']}%"
        )

        st.divider()

conn.close()

if st.button("Logout"):

    st.session_state.clear()

    st.success(
        "Logged Out Successfully"
    )