import streamlit as st
import pandas as pd
from utils.data import progress

# ---- role guard ----
if "role" not in st.session_state or st.session_state.role != "admin":
    st.error("🔐 Admin access only. Please log in as admin from the main app.")
    st.stop()
# --------------------

st.header("⚙️ Admin Dashboard")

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

col1, col2, col3 = st.columns(3)
with col1:
    st.metric("Users", 150)
with col2:
    st.metric("Courses", 25)
with col3:
    st.metric("Completion", "72%")

st.subheader("🏆 Leaderboard (AI Risk Flag)")

leaderboard = (
    progress.groupby("user_id")["progress"]
    .sum()
    .reset_index()
    .sort_values("progress", ascending=False)
)

leaderboard = add_risk_status(leaderboard, progress_col="progress")

st.dataframe(leaderboard, use_container_width=True)
