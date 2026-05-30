import streamlit as st
from database.db import get_connection

st.set_page_config(page_title="Login", page_icon="🔐")

st.title("🔐 User Login")

email = st.text_input("Email")

password = st.text_input(
    "Password",
    type="password"
)

if st.button("Login"):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT * FROM users
        WHERE email=? AND password=?
        """,
        (email, password)
    )

    user = cursor.fetchone()

    conn.close()

    if user:

        st.session_state["logged_in"] = True
        st.session_state["user_id"] = user["id"]
        st.session_state["name"] = user["name"]
        st.session_state["email"] = user["email"]
        st.session_state["skills"] = user["skills"]
        st.session_state["interests"] = user["interests"]

        st.success("Login Successful")

    else:

        st.error("Invalid Email or Password")