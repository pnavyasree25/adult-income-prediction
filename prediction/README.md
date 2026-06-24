# Income Prediction Project

A Django web application that predicts income based on demographic data.

## Quick Setup

1. Extract the zip file
2. Create and activate virtual environment:

   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Create models directory if it doesn't exist:

   ```bash
   mkdir models
   ```

5. Train model (if needed):

   ```bash
   python train_model.py
   ```

6. Run server:

   ```bash
   python manage.py runserver
   ```

7. Access at <http://127.0.0.1:8000/>

## Usage Guide

1. Go to "Predict" page
2. Enter demographic data:
   - Age
   - Education level
   - Occupation
   - Hours worked per week
   - Gender
3. Click "Predict" button
