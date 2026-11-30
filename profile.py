from datetime import date
import streamlit as st

def show_student_profile():
    st.header("👤 Student Profile Dashboard")
    st.write("Enter student information and submit the form to display the saved profile.")

    with st.form("student_profile_form"):
        name = st.text_input("Full Name")
        email = st.text_input("Email Address")
        mobile = st.text_input("Mobile Number")
        dob = st.date_input("Date of Birth", value=date(2005, 1, 1), min_value=date(1950, 1, 1))
        c1, c2 = st.columns(2)
        with c1:
            department = st.selectbox("Department", ["CSE", "ISE", "ECE", "EEE", "Mechanical", "Civil", "Other"])
        with c2:
            semester = st.selectbox("Semester", list(range(1, 9)))
        gender = st.radio("Gender", ["Male", "Female", "Other", "Prefer not to say"], horizontal=True)
        skills = st.multiselect("Technical Skills", ["Python", "C", "C++", "Java", "HTML", "CSS", "JavaScript", "SQL", "Excel"])
        description = st.text_area("About the Student")
        submitted = st.form_submit_button("Save Profile")

    if submitted:
        if not name.strip() or not email.strip() or not mobile.strip():
            st.warning("Please fill in the name, email address, and mobile number.")
        elif "@" not in email or "." not in email:
            st.warning("Please enter a valid email address.")
        elif not mobile.strip().replace("+", "").replace(" ", "").isdigit():
            st.warning("Please enter a valid mobile number.")
        else:
            record = {
                "Name": name.strip(), "Email": email.strip(), "Mobile": mobile.strip(),
                "Date of Birth": dob.isoformat(), "Department": department,
                "Semester": semester, "Gender": gender, "Skills": skills,
                "Description": description.strip(),
            }
            st.session_state.student_profiles.append(record)
            st.success("Student profile saved for this session!")

    if st.session_state.student_profiles:
        st.subheader("Saved Student Profiles")
        for index, profile in enumerate(reversed(st.session_state.student_profiles), start=1):
            with st.expander(f"{index}. {profile['Name']} — {profile['Department']}"):
                for key, value in profile.items():
                    st.write(f"**{key}:** {', '.join(value) if isinstance(value, list) else value}")
