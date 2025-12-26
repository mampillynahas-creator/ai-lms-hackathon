import streamlit as st
from utils.auth import mock_login
from utils.data import load_mock_data, users
import streamlit.components.v1 as components

st.title("🚀 AI-Powered Learning Management System")
st.markdown("***DataiX3 × Linnk Academy AI Hackathon 2025***")

courses, users, progress = load_mock_data()

st.markdown(
    "- Personalized **AI recommendations** for learners\n"
    "- **Dropout risk prediction** and **AI risk flags** for admins & instructors\n"
    "- Role-based dashboards for learners, instructors, and admins"
)

# -------- Session State --------
if "user_id" not in st.session_state:
    st.session_state.user_id = None
    st.session_state.role = None
    st.session_state.user_name = None
# -------------------------------

# ------------- LOGIN -----------
if st.session_state.user_id is None:
    st.markdown("### 🔐 Secure Login")

    with st.form("login"):
        col1, col2 = st.columns([2, 1])

        with col1:
            email = st.text_input("Email", placeholder="learner@test.com")
        with col2:
            role = st.selectbox("Role", ["learner", "instructor", "admin"])

        if st.form_submit_button("🚀 Enter LMS"):
            uid, user_role = mock_login(email)
            if uid and user_role == role:
                st.session_state.user_id = uid
                st.session_state.role = user_role

                user_info = users[users["user_id"] == uid].iloc[0]
                st.session_state.user_name = user_info["name"]

                st.rerun()
            else:
                st.error("❌ Invalid credentials")
# -------------------------------

# -------- DASHBOARD SHELL ------
else:
    st.sidebar.markdown(f"👋 **{st.session_state.user_name}**")
    st.sidebar.markdown(f"🎭 **{st.session_state.role.title()}**")

    if st.sidebar.button("🔐 Logout"):
        for key in ["user_id", "role", "user_name"]:
            del st.session_state[key]
        st.rerun()
# -------------------------------
