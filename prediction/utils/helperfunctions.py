import pickle
import os


def get_model_path():
    """
    Returns the path to the model file.
    """
    return 'models/model.pkl'


def load_pickle_file():
    data = None
    if os.path.exists('models/model.pkl'):
        if os.path.isfile('models/model.pkl'):
            # Open the pickle file and load the data
            with open(get_model_path(), 'rb') as f:
                data = pickle.load(f)

    return data