import streamlit as st

RATING_LABELS = ["Teaching", "Course Content", "Laboratories"]

def show_student_feedback():
    st.header("⭐ Student Feedback Dashboard")
    st.write("Share your feedback and rate the learning experience.")

    with st.form("feedback_form"):
        student_name = st.text_input("Student Name")
        department = st.selectbox("Department", ["CSE", "ISE", "ECE", "EEE", "Mechanical", "Civil", "Other"])
        subject = st.selectbox("Subject", ["Python", "Java", "Data Structures", "Computer Organization", "Mathematics", "Other"])
        ratings = {}
        for label in RATING_LABELS:
            ratings[label] = st.slider(f"{label} Rating", 1, 5, 3)
        suggestions = st.text_area("Suggestions / Comments")
        submitted = st.form_submit_button("Submit Feedback")

    if submitted:
        if not student_name.strip():
            st.warning("Please enter your name before submitting feedback.")
        else:
            record = {
                "Student": student_name.strip(),
                "Department": department,
                "Subject": subject,
                **ratings,
                "Average": sum(ratings.values()) / len(ratings),
                "Suggestions": suggestions.strip(),
            }
            st.session_state.feedback_records.append(record)
            st.success("Thank you! Your feedback has been submitted.")

    records = st.session_state.feedback_records
    if records:
        st.subheader("Feedback Summary")
        averages = {
            label: sum(item[label] for item in records) / len(records)
            for label in RATING_LABELS
        }
        cols = st.columns(3)
        for col, label in zip(cols, RATING_LABELS):
            col.metric(f"Average {label}", f"{averages[label]:.2f}/5")

        st.subheader("Submitted Feedback")
        st.dataframe(records, use_container_width=True)

        st.subheader("Average Rating by Category")
        st.line_chart(averages)
