from sklearn.neighbors import NearestNeighbors
from sklearn.linear_model import LogisticRegression
import numpy as np

def get_recommendations(user_id, progress, courses, n=3):
    user_item = progress.pivot_table(
        index='user_id', columns='course_id', values='progress', fill_value=0
    )

    if user_id not in user_item.index:
        return courses.head(n)

    n_samples = user_item.shape[0]
    if n_samples <= 1:
        return courses.head(n)

    k = min(n + 1, n_samples)

    model = NearestNeighbors(metric='cosine', algorithm='brute', n_neighbors=k)
    model.fit(user_item)

    distances, indices = model.kneighbors(
        [user_item.loc[user_id]], n_neighbors=k
    )

    rec_ids = indices[0][1:]
    return courses[courses['id'].isin(rec_ids)]

def predict_dropout_risk(user_id, progress):
    """Simple dropout prediction using avg progress."""
    user_prog = progress[progress['user_id'] == user_id]['progress'].mean()

    # Mock training data
    X = np.array([[65], [45], [85], [30]])
    y = np.array([0, 1, 0, 1])  # 0=stay, 1=dropout

    model = LogisticRegression()
    model.fit(X, y)

    risk = model.predict_proba([[user_prog]])[0][1]
    return risk * 100
