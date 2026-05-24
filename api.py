from flask import Flask, request, jsonify

import numpy as np
import joblib

# =====================================================
# INITIALIZE FLASK API
# =====================================================

api = Flask(__name__)

# =====================================================
# LOAD MODEL
# =====================================================

model = joblib.load(
    'hiring_urgency_model.pkl'
)

# =====================================================
# HOME ROUTE
# =====================================================

@api.route('/')
def home():

    return jsonify({

        'message': 'Recruitment Analytics API Running'

    })

# =====================================================
# PREDICTION ROUTE
# =====================================================

@api.route('/predict', methods=['POST'])
def predict():

    try:

        data = request.get_json()

        experience = float(
            data['experience']
        )

        salary_min = float(
            data['salary_min']
        )

        salary_max = float(
            data['salary_max']
        )

        hiring_score = float(
            data['hiring_score']
        )

        company_volume = float(
            data['company_volume']
        )

        days_posted = float(
            data['days_posted']
        )

        avg_salary = (
            salary_min + salary_max
        ) / 2

        salary_range = (
            salary_max - salary_min
        )

        skills_count = 5

        features = np.array([[

            salary_min,
            salary_max,
            hiring_score,
            company_volume,
            days_posted,
            avg_salary,
            salary_range,
            skills_count

        ]])

        prediction = model.predict(
            features
        )[0]

        prediction_map = {

            0: "Low Hiring Activity",
            1: "Medium Hiring Activity",
            2: "High Hiring Activity"

        }

        result = prediction_map.get(
            prediction,
            str(prediction)
        )

        return jsonify({

            'prediction': result

        })

    except Exception as e:

        return jsonify({

            'error': str(e)

        })

# =====================================================
# RUN API
# =====================================================

if __name__ == '__main__':

    api.run(

        debug=True,
        port=5001

    )