import numpy as np
import pickle
from sklearn.linear_model import LogisticRegression

from utils.helperfunctions import get_model_path

def train_model():
    """
    Train a logistic regression model on a sample dataset and save it to a .pkl file.
    This is a simplified example for demonstration purposes.
    """
    # Sample data: features and labels
    # Features: [age, education, occupation
    # Sample feature matrix (X) and target labels (y)
    # Features: [age, education, occupation, hours_per_week, gender]
    # Labels: 0 = <=50K, 1 = >50K
    X = np.array([
        [25, 0, 0, 40, 0],  # Young, low edu, low job, male
        [45, 1, 1, 50, 1],  # Middle age, HS grad, some skills, female
        [35, 2, 2, 60, 0],  # Grad, skilled, long hours, male
        [29, 3, 3, 20, 1],  # Some college, part-time, female
        [50, 4, 4, 45, 0],  # Older, experienced, male
    ])
    y = np.array([0, 1, 1, 0, 1])  # Labels: 0 or 1

    # Train the model
    model = LogisticRegression()
    model.fit(X, y)

    # Save to a .pkl file
    with open((get_model_path()), 'wb') as f:
        pickle.dump(model, f)

    print("Model trained and saved as model.pkl")


if __name__ == "__main__":
        train_model()
