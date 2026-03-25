import streamlit as st

st.title("🔐 Login Form")

# Dummy user credentials (for demo)
USERNAME = "admin"
PASSWORD = "1234"

# Session state for login
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

# Login form
if not st.session_state.logged_in:
    with st.form("login_form"):
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")
        submit = st.form_submit_button("Login")

        if submit:
            if username == USERNAME and password == PASSWORD:
                st.session_state.logged_in = True
                st.success("✅ Login Successful!")
            else:
                st.error("❌ Invalid Username or Password")

# After login
if st.session_state.logged_in:
    st.write("🎉 Welcome to the Dashboard!")
    
    if st.button("Logout"):
        st.session_state.logged_in = False
        st.warning("🔓 Logged out")