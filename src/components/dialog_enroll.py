import time
import streamlit as st
from src.database.db import enroll_student_to_subject
from src.database.config import supabase


@st.dialog("Enroll in Subject")
def enroll_dialog():
    st.write("Enter the subject code provided by your teacher to enroll")
    join_code = st.text_input("Subject Code", placeholder="Eg. CS101").strip()

    if st.button("Enroll now", type="primary", width="stretch", key="enroll_now_dialog_btn"):
        if join_code:
            res = (
                supabase.table("subjects")
                .select("subject_id, name, subject_code")
                .ilike("subject_code", join_code)
                .execute()
            )
            if res.data:
                subject = res.data[0]
                student_id = st.session_state.student_data["student_id"]

                check = (
                    supabase.table("subject_students")
                    .select("*")
                    .eq("subject_id", subject["subject_id"])
                    .eq("student_id", student_id)
                    .execute()
                )
                if check.data:
                    st.warning("You are already enrolled in this program")
                else:
                    enroll_student_to_subject(student_id, subject["subject_id"])
                    st.success("Successfully enrolled!")
                    time.sleep(1)
                    st.rerun()
            else:
                st.error("Invalid subject code. Please check with your teacher.")
        else:
            st.warning("Please enter a subject code")


@st.dialog("Quick Enrollment")
def auto_enroll_dialog(subject_code):
    student_id = st.session_state.student_data["student_id"]
    clean_code = subject_code.strip()

    res = (
        supabase.table("subjects")
        .select("subject_id, name")
        .ilike("subject_code", clean_code)
        .execute()
    )
    if not res.data:
        st.error("Subject Code not found!")
        if st.button("Close", width="stretch", key="quick_enroll_close_btn"):
            st.query_params.clear()
            st.rerun()
        return

    subject = res.data[0]

    check = (
        supabase.table("subject_students")
        .select("*")
        .eq("subject_id", subject["subject_id"])
        .eq("student_id", student_id)
        .execute()
    )
    if check.data:
        st.info("You're already enrolled!")
        if st.button("Got it!", width="stretch", key="quick_enroll_got_it_btn"):
            st.query_params.clear()
            st.rerun()
        return

    st.markdown(f"Would you like to enroll in **{subject['name']}**?")

    col1, col2 = st.columns(2)

    with col1:
        if st.button("No thanks", width="stretch", key="quick_enroll_no_btn"):
            st.query_params.clear()
            st.rerun()
    with col2:
        if st.button("Yes enroll now!", type="primary", width="stretch", key="quick_enroll_yes_btn"):
            enroll_student_to_subject(student_id, subject["subject_id"])
            st.success("Joined successfully!")
            st.query_params.clear()
            time.sleep(1.5)
            st.rerun()
