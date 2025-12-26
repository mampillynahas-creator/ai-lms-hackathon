import streamlit as st
from utils.data import courses, progress, users
from utils.ai_models import get_recommendations, predict_dropout_risk

# ---- role guard ----
if "role" not in st.session_state or st.session_state.role != "learner":
    st.error("🔐 Learner access only. Please log in as learner from the main app.")
    st.stop()
# --------------------

def main():
    user_id = st.session_state.user_id

    st.header("🧑🎓 Learner Dashboard")

    # Metrics
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Courses", 3)
    with col2:
        st.metric("Progress", "65%")
    with col3:
        st.metric("Badges", 2)
    with col4:
        risk = predict_dropout_risk(user_id, progress)
        st.metric("AI Dropout Risk", f"{risk:.0f}%")

    # Recommendations
    st.subheader("✨ AI Recommendations")
    recs = get_recommendations(user_id, progress, courses)

    for _, course in recs.iterrows():
        if st.button(course["name"]):
            st.balloons()
            st.success(f"Started {course['name']}!")

if st.session_state.get("role") == "learner":
    main()
