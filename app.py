from flask import Flask, render_template, request

import numpy as np
import pandas as pd

import joblib

# ======================================================
# INITIALIZE FLASK
# ======================================================

app = Flask(__name__)

# ======================================================
# LOAD MODELS
# ======================================================

hiring_model = joblib.load(
    'hiring_urgency_model.pkl'
)

salary_model = joblib.load(
    'salary_prediction_model.pkl'
)

# ======================================================
# HOME PAGE
# ======================================================

@app.route('/')
def home():

    return render_template('index.html')

# ======================================================
# HIRING URGENCY PREDICTION
# ======================================================

@app.route('/predict', methods=['POST'])
def predict():

    try:

        experience = float(
            request.form['experience']
        )

        salary_min = float(
            request.form['salary_min']
        )

        salary_max = float(
            request.form['salary_max']
        )

        hiring_score = float(
            request.form['hiring_score']
        )

        company_volume = float(
            request.form['company_volume']
        )

        days_posted = float(
            request.form['days_posted']
        )

        avg_salary = (
            salary_min + salary_max
        ) / 2

        salary_range = (
            salary_max - salary_min
        )

        features = np.array([[

            experience,
            salary_min,
            salary_max,
            hiring_score,
            company_volume,
            days_posted,
            avg_salary,
            salary_range

        ]])

        prediction = hiring_model.predict(features)

        result = prediction[0]

        return render_template(
            'index.html',
            prediction_text=f'Hiring Urgency Prediction: {result}'
        )

    except Exception as e:

        return render_template(
            'index.html',
            prediction_text=str(e)
        )

# ======================================================
# SALARY PAGE
# ======================================================

@app.route('/salary')
def salary_page():

    return render_template('salary.html')

# ======================================================
# SALARY PREDICTION
# ======================================================

@app.route('/predict_salary', methods=['POST'])
def predict_salary():

    try:

        experience = float(
            request.form['experience']
        )

        hiring_score = float(
            request.form['hiring_score']
        )

        company_volume = float(
            request.form['company_volume']
        )

        days_posted = float(
            request.form['days_posted']
        )

        features = np.array([[

            experience,
            hiring_score,
            company_volume,
            days_posted

        ]])

        prediction = salary_model.predict(features)

        result = round(prediction[0], 2)

        return render_template(
            'salary.html',
            salary_text=f'Predicted Salary: ₹ {result}'
        )

    except Exception as e:

        return render_template(
            'salary.html',
            salary_text=str(e)
        )

# ======================================================
# DASHBOARD
# ======================================================

@app.route('/dashboard')
def dashboard():

    return render_template('dashboard.html')

# ======================================================
# MAIN
# ======================================================

if __name__ == '__main__':

    app.run(debug=True)