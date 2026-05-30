import streamlit as st
from database.db import get_connection

st.set_page_config(page_title="Register", page_icon="📝")

st.title("📝 User Registration")

name = st.text_input("Full Name")

email = st.text_input("Email")

password = st.text_input(
    "Password",
    type="password"
)

skills = st.multiselect(
    "Select Skills",
    [
        "Python",
        "Java",
        "AI",
        "Machine Learning",
        "Data Science",
        "Cyber Security",
        "React",
        "HTML",
        "CSS",
        "JavaScript",
        "AWS"
    ]
)

interests = st.multiselect(
    "Select Interests",
    [
        "Artificial Intelligence",
        "Web Development",
        "Data Science",
        "Cyber Security",
        "Cloud Computing"
    ]
)

if st.button("Register"):

    if not name or not email or not password:

        st.error("Please fill all required fields")

    else:

        try:

            conn = get_connection()
            cursor = conn.cursor()

            cursor.execute(
                """
                INSERT INTO users
                (name, email, password, skills, interests)
                VALUES (?, ?, ?, ?, ?)
                """,
                (
                    name,
                    email,
                    password,
                    ",".join(skills),
                    ",".join(interests)
                )
            )

            conn.commit()
            conn.close()

            st.success("Registration Successful")

        except Exception as e:

            st.error("Email already exists")