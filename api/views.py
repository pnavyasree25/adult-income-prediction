import numpy as np
import pickle
from django.shortcuts import render, redirect
from django.contrib import messages

import train_model
from utils.helperfunctions import load_pickle_file

# Load the trained model (ensure it's in the same directory)


def home(request):
    return render(request, 'index.html')


def predict(request):
    if request.method == 'POST':
        try:
            model = load_pickle_file()
            if not model:
                train_model.train_model()
                model = load_pickle_file()
            if not model:
                messages.error(
                    request, "Model could not be loaded. Please train the model first.")
                return render(request, 'predict.html')

            age = int(request.POST.get('age'))
            education = request.POST.get('education')
            occupation = request.POST.get('occupation')
            hours = int(request.POST.get('hours_per_week'))
            gender = request.POST.get('gender')

            # Sample encoding — update this to match your real preprocessing
            education_dict = {'Bachelors': 0, 'HS-grad': 1, 'Masters': 2,
                              'Some-college': 3, 'Assoc-acdm': 4, '11th': 5}
            occupation_dict = {'Exec-managerial': 0, 'Craft-repair': 1,
                               'Sales': 2, 'Prof-specialty': 3, 'Other-service': 4}
            gender_dict = {'Male': 0, 'Female': 1}

            features = np.array([[age, education_dict[education],
                                occupation_dict[occupation], hours, gender_dict[gender]]])
            prediction = model.predict(features)

            result = '>50K' if prediction[0] == 1 else '<=50K'

            messages.success(
                request, f"Prediction successful! Your income category is predicted to be {result}.")

            context = {
                "result": result,
                "input_data": {
                    "age": age,
                    "education": education,
                    "occupation": occupation,
                    "hours": hours,
                    "gender": gender
                }
            }
            return render(request, 'predict.html', context)
        except Exception as e:
            messages.error(request, f"Error during prediction: {str(e)}")
            context = {
                "error": str(e)
            }
            return render(request, 'predict.html', context)

    return render(request, 'predict.html')


def about(request):
    return render(request, 'about.html')


def contact(request):
    return render(request, 'contact.html')


def model(request):
    return render(request, 'model.html')


def dataset(request):
    return render(request, 'dataset.html')
import numpy as np
import pickle
from django.shortcuts import render, redirect
from django.contrib import messages

import train_model
from utils.helperfunctions import load_pickle_file

# Load the trained model (ensure it's in the same directory)


def home(request):
    return render(request, 'index.html')


def predict(request):
    if request.method == 'POST':
        try:
            model = load_pickle_file()
            if not model:
                train_model.train_model()
                model = load_pickle_file()
            if not model:
                messages.error(
                    request, "Model could not be loaded. Please train the model first.")
                return render(request, 'predict.html')

            age = int(request.POST.get('age'))
            education = request.POST.get('education')
            occupation = request.POST.get('occupation')
            hours = int(request.POST.get('hours_per_week'))
            gender = request.POST.get('gender')

            # Sample encoding — update this to match your real preprocessing
            education_dict = {'Bachelors': 0, 'HS-grad': 1, 'Masters': 2,
                              'Some-college': 3, 'Assoc-acdm': 4, '11th': 5}
            occupation_dict = {'Exec-managerial': 0, 'Craft-repair': 1,
                               'Sales': 2, 'Prof-specialty': 3, 'Other-service': 4}
            gender_dict = {'Male': 0, 'Female': 1}

            features = np.array([[age, education_dict[education],
                                occupation_dict[occupation], hours, gender_dict[gender]]])
            prediction = model.predict(features)

            result = '>50K' if prediction[0] == 1 else '<=50K'

            messages.success(
                request, f"Prediction successful! Your income category is predicted to be {result}.")

            context = {
                "result": result,
                "input_data": {
                    "age": age,
                    "education": education,
                    "occupation": occupation,
                    "hours": hours,
                    "gender": gender
                }
            }
            return render(request, 'predict.html', context)
        except Exception as e:
            messages.error(request, f"Error during prediction: {str(e)}")
            context = {
                "error": str(e)
            }
            return render(request, 'predict.html', context)

    return render(request, 'predict.html')


def about(request):
    return render(request, 'about.html')


def contact(request):
    return render(request, 'contact.html')


def model(request):
    return render(request, 'model.html')


def dataset(request):
    return render(request, 'dataset.html')
import numpy as np
import pickle
from django.shortcuts import render, redirect
from django.contrib import messages

import train_model
from utils.helperfunctions import load_pickle_file

# Load the trained model (ensure it's in the same directory)


def home(request):
    return render(request, 'index.html')


def predict(request):
    if request.method == 'POST':
        try:
            model = load_pickle_file()
            if not model:
                train_model.train_model()
                model = load_pickle_file()
            if not model:
                messages.error(
                    request, "Model could not be loaded. Please train the model first.")
                return render(request, 'predict.html')

            age = int(request.POST.get('age'))
            education = request.POST.get('education')
            occupation = request.POST.get('occupation')
            hours = int(request.POST.get('hours_per_week'))
            gender = request.POST.get('gender')

            # Sample encoding — update this to match your real preprocessing
            education_dict = {'Bachelors': 0, 'HS-grad': 1, 'Masters': 2,
                              'Some-college': 3, 'Assoc-acdm': 4, '11th': 5}
            occupation_dict = {'Exec-managerial': 0, 'Craft-repair': 1,
                               'Sales': 2, 'Prof-specialty': 3, 'Other-service': 4}
            gender_dict = {'Male': 0, 'Female': 1}

            features = np.array([[age, education_dict[education],
                                occupation_dict[occupation], hours, gender_dict[gender]]])
            prediction = model.predict(features)

            result = '>50K' if prediction[0] == 1 else '<=50K'

            messages.success(
                request, f"Prediction successful! Your income category is predicted to be {result}.")

            context = {
                "result": result,
                "input_data": {
                    "age": age,
                    "education": education,
                    "occupation": occupation,
                    "hours": hours,
                    "gender": gender
                }
            }
            return render(request, 'predict.html', context)
        except Exception as e:
            messages.error(request, f"Error during prediction: {str(e)}")
            context = {
                "error": str(e)
            }
            return render(request, 'predict.html', context)

    return render(request, 'predict.html')


def about(request):
    return render(request, 'about.html')


def contact(request):
    return render(request, 'contact.html')


def model(request):
    return render(request, 'model.html')


def dataset(request):
    return render(request, 'dataset.html')
import numpy as np
import pickle
from django.shortcuts import render, redirect
from django.contrib import messages

import train_model
from utils.helperfunctions import load_pickle_file

# Load the trained model (ensure it's in the same directory)


def home(request):
    return render(request, 'index.html')


def predict(request):
    if request.method == 'POST':
        try:
            model = load_pickle_file()
            if not model:
                train_model.train_model()
                model = load_pickle_file()
            if not model:
                messages.error(
                    request, "Model could not be loaded. Please train the model first.")
                return render(request, 'predict.html')

            age = int(request.POST.get('age'))
            education = request.POST.get('education')
            occupation = request.POST.get('occupation')
            hours = int(request.POST.get('hours_per_week'))
            gender = request.POST.get('gender')

            # Sample encoding — update this to match your real preprocessing
            education_dict = {'Bachelors': 0, 'HS-grad': 1, 'Masters': 2,
                              'Some-college': 3, 'Assoc-acdm': 4, '11th': 5}
            occupation_dict = {'Exec-managerial': 0, 'Craft-repair': 1,
                               'Sales': 2, 'Prof-specialty': 3, 'Other-service': 4}
            gender_dict = {'Male': 0, 'Female': 1}

            features = np.array([[age, education_dict[education],
                                occupation_dict[occupation], hours, gender_dict[gender]]])
            prediction = model.predict(features)

            result = '>50K' if prediction[0] == 1 else '<=50K'

            messages.success(
                request, f"Prediction successful! Your income category is predicted to be {result}.")

            context = {
                "result": result,
                "input_data": {
                    "age": age,
                    "education": education,
                    "occupation": occupation,
                    "hours": hours,
                    "gender": gender
                }
            }
            return render(request, 'predict.html', context)
        except Exception as e:
            messages.error(request, f"Error during prediction: {str(e)}")
            context = {
                "error": str(e)
            }
            return render(request, 'predict.html', context)

    return render(request, 'predict.html')


def about(request):
    return render(request, 'about.html')


def contact(request):
    return render(request, 'contact.html')


def model(request):
    return render(request, 'model.html')


def dataset(request):
    return render(request, 'dataset.html')