def mock_login(email):
    """Mock Firebase Auth for demo"""
    mock_users = {
        'learner@test.com': {'uid': 1, 'role': 'learner'},
        'learner2@test.com': {'uid': 2, 'role': 'learner'},
        'instructor@test.com': {'uid': 3, 'role': 'instructor'},
        'admin@test.com': {'uid': 4, 'role': 'admin'}
    }
    return mock_users.get(email, {}).get('uid'), mock_users.get(email, {}).get('role')
