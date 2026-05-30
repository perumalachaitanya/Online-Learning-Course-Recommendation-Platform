import streamlit as st
from recommendation.recommender import get_recommendations
from data.course_images import COURSE_IMAGES

st.set_page_config(
    page_title="Recommendations",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 Personalized Course Recommendations")

if not st.session_state.get("logged_in"):

    st.warning("Please Login First")
    st.stop()

recommendations = get_recommendations(
    st.session_state["user_id"]
)

if len(recommendations) == 0:

    st.info(
        "No Recommendations Available"
    )

else:

    for item in recommendations:

        course = item["course"]

        if course["title"] in COURSE_IMAGES:

            st.image(
                COURSE_IMAGES[course["title"]],
                width=250
            )

        st.subheader(
            course["title"]
        )

        st.write(
            f"📂 Category: {course['category']}"
        )

        st.write(
            f"🛠 Skills: {course['skills']}"
        )

        st.write(
            f"⭐ Recommendation Score: {item['score']}"
        )

        st.write(
            f"📝 Description: {course['description']}"
        )

        st.divider()