import streamlit as st
import pandas as pd
from utils.data import progress

# ---- role guard ----
if "role" not in st.session_state or st.session_state.role != "instructor":
    st.error("🔐 Instructor access only. Please log in as instructor from the main app.")
    st.stop()
# --------------------

st.header("👨🏫 Instructor Dashboard")

# ---------- helper: AI-style risk ----------
def add_risk_status(df, progress_col="progress"):
    def classify(p):
        if p < 40:
            return "At risk"
        elif p < 70:
            return "On track"
        else:
            return "High performer"

    df = df.copy()
    df["risk_status"] = df[progress_col].apply(classify)
    return df
# -------------------------------------------

tab1, tab2 = st.tabs(["📤 Upload", "👥 Students"])

with tab1:
    video = st.file_uploader("Video", type=["mp4"])
    if video:
        st.video(video)

    course_name = st.text_input("New Course")
    if st.button("Create") and course_name:
        st.success(f"{course_name} created!")

with tab2:
    st.subheader("Student Progress (AI Risk Flag)")

    students_df = (
        progress.groupby("user_id")["progress"]
        .mean()
        .reset_index()
        .sort_values("progress", ascending=False)
    )

    students_df = add_risk_status(students_df, progress_col="progress")

    st.dataframe(students_df, use_container_width=True)
