import streamlit as st
from sales import show_sales_dashboard
from profile import show_student_profile
from feedback import show_student_feedback
from images import show_image_upload

st.set_page_config(
    page_title="College Management & Analytics Dashboard",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Demo credentials for this academic mini-project.
# For a real application, use hashed passwords and a database.
DEMO_USERNAME = "admin"
DEMO_PASSWORD = "admin123"

def initialize_state():
    defaults = {
        "logged_in": False,
        "student_profiles": [],
        "feedback_records": [],
        "uploaded_images": [],
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value

def show_login():
    st.title("🎓 College Management & Analytics Dashboard")
    st.subheader("Login to continue")
    st.write("Welcome! Sign in to access the dashboard modules.")

    with st.form("login_form"):
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")
        submitted = st.form_submit_button("Login", use_container_width=True)

    if submitted:
        if username == DEMO_USERNAME and password == DEMO_PASSWORD:
            st.session_state.logged_in = True
            st.session_state.username = username
            st.success("Login successful!")
            st.rerun()
        else:
            st.error("Invalid username or password. Please try again.")

def main():
    initialize_state()

    if not st.session_state.logged_in:
        show_login()
        st.caption("Demo login: username `admin` | password `admin123`")
        return

    st.sidebar.title("🎓 College Dashboard")
    st.sidebar.success(f"Logged in as {st.session_state.get('username', 'User')}")

    page = st.sidebar.radio(
        "Navigation",
        ["Sales Analysis", "Student Profile", "Student Feedback", "Image Upload"],
    )

    if st.sidebar.button("Logout", use_container_width=True):
        st.session_state.logged_in = False
        st.session_state.pop("username", None)
        st.rerun()

    st.title("College Management & Analytics Dashboard")
    st.caption("A five-module interactive platform built with Python and Streamlit.")

    if page == "Sales Analysis":
        show_sales_dashboard()
    elif page == "Student Profile":
        show_student_profile()
    elif page == "Student Feedback":
        show_student_feedback()
    elif page == "Image Upload":
        show_image_upload()

if __name__ == "__main__":
    main()
