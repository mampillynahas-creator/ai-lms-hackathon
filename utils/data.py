import pandas as pd
import streamlit as st

@st.cache_data
def load_mock_data():
    courses = pd.DataFrame({
        'id': [1,2,3,4,5,6,7],
        'name': ['Python Basics', 'ML Fundamentals', 'Deep Learning', 
                'Data Viz', 'Web Dev', 'NLP', 'CV'],
        'category': ['Programming', 'ML', 'ML', 'Data', 'Web', 'NLP', 'CV'],
        'duration': [20, 30, 40, 25, 35, 28, 32]
    })
    
    users = pd.DataFrame({
        'user_id': [1,2,3,4],
        'name': ['John Doe', 'Jane Smith', 'Bob Wilson', 'Alice Brown'],
        'email': ['learner@test.com', 'learner2@test.com', 'instructor@test.com', 'admin@test.com'],
        'role': ['learner', 'learner', 'instructor', 'admin']
    })
    
    progress = pd.DataFrame({
        'user_id': [1,1,2,3],
        'course_id': [1,2,1,5],
        'progress': [85, 45, 90, 100],
        'completed': [True, False, True, True]
    })
    return courses, users, progress

courses, users, progress = load_mock_data()
