"""CareerBridge AI - Home page. Run with:  streamlit run app.py
Other pages live in the pages/ folder; Streamlit builds the sidebar navigation from them automatically."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import streamlit as st

from config.settings import APP_NAME, APP_TAGLINE
from modules.student_profile import StudentProfileManager
from utils.ui import demo_notice, setup_page

db, student = setup_page(APP_NAME, APP_TAGLINE, "🌉")
demo_notice(db)

if student:
    st.success(f"Welcome back, {student.full_name}! Use the sidebar to open the Dashboard, "
               "Internship Finder, Scholarship Recommender and more.")
    if st.button("Sign out"):
        st.session_state.pop("student_id", None)
        st.rerun()
else:
    left, right = st.columns(2)
    with left:
        st.subheader("Load an existing profile")
        email = st.text_input("Email address", key="login_email")
        if st.button("Load profile"):
            loaded = StudentProfileManager(db).load_by_email(email)
            if loaded:
                st.session_state["student_id"] = loaded.id
                st.rerun()
            else:
                st.error("No profile found for this email.")
    with right:
        st.subheader("New here?")
        st.write("Create your profile on the **Student Profile** page in the sidebar. "
                 "CareerBridge AI then ranks internships and scholarships for you and explains every match.")

st.divider()
c1, c2, c3 = st.columns(3)
c1.markdown("#### 🔎 Internship Finder\nSearch, filter and get ranked internships with matched and missing skills.")
c2.markdown("#### 🎓 Scholarship Recommender\nEligibility is checked separately from ranking, so a high score never hides a failed rule.")
c3.markdown("#### 📄 Resume Analyzer\nCompare your PDF resume with an internship. Nothing is stored unless you choose to.")
st.caption("This is a local student project. It has no password login: anyone with access to this computer "
           "and your email can load your profile. Do not deploy it publicly without adding authentication.")
