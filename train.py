import pandas as pd
import numpy as np

from sklearn.model_selection import train_test_split

from sklearn.preprocessing import LabelEncoder

from sklearn.ensemble import (
    RandomForestClassifier,
    RandomForestRegressor
)

from sklearn.metrics import (
    accuracy_score,
    classification_report,
    mean_absolute_error,
    r2_score
)

import joblib

# =========================================================
# LOAD DATASET
# =========================================================

print("Loading Dataset...")

df = pd.read_csv(
    'Final_Dataset.csv'
)

print(df.head())

# =========================================================
# DATA CLEANING
# =========================================================

print("\nCleaning Data...")

# REMOVE EMPTY COLUMN

if 'Education' in df.columns:

    df.drop(
        columns=['Education'],
        inplace=True
    )

# CLEAN SKILLS COLUMN

df['Skills'] = (
    df['Skills']
    .astype(str)
    .str.replace(
        'Unknown',
        '',
        case=False
    )
    .str.replace(
        'nan',
        '',
        case=False
    )
)

# =========================================================
# HANDLE MISSING VALUES
# =========================================================

print("\nHandling Missing Values...")

num_cols = df.select_dtypes(
    include=np.number
).columns

for col in num_cols:

    df[col] = df[col].fillna(
        df[col].median()
    )

cat_cols = df.select_dtypes(
    include='object'
).columns

for col in cat_cols:

    df[col] = df[col].fillna(
        'Unknown'
    )

# =========================================================
# FEATURE ENGINEERING
# =========================================================

print("\nFeature Engineering...")

# AVERAGE SALARY

df['Average Salary'] = (
    df['Salary Min'] +
    df['Salary Max']
) / 2

# SALARY RANGE

df['Salary Range'] = (
    df['Salary Max'] -
    df['Salary Min']
)

# DESCRIPTION LENGTH

df['Description Length'] = (
    df['Description']
    .astype(str)
    .apply(len)
)

# SKILLS COUNT

df['Skills Count'] = (
    df['Skills']
    .astype(str)
    .apply(
        lambda x: len(
            x.split(',')
        )
    )
)

# =========================================================
# LABEL ENCODING
# =========================================================

print("\nEncoding Columns...")

encoders = {}

cat_cols = df.select_dtypes(
    include='object'
).columns

for col in cat_cols:

    le = LabelEncoder()

    df[col] = le.fit_transform(
        df[col].astype(str)
    )

    encoders[col] = le

# SAVE ENCODERS

joblib.dump(
    encoders,
    'label_encoders.pkl'
)

# =========================================================
# HIRING URGENCY PREDICTION
# =========================================================

print("\nTraining Hiring Urgency Model...")

target = 'Hiring Urgency'

# FEATURES

features = [

    'Salary Min',
    'Salary Max',
    'Hiring Score',
    'Company Hiring Volume',
    'Days Since Posted',
    'Average Salary',
    'Salary Range',
    'Skills Count'

]

X = df[features]

y = df[target]

# SPLIT DATA

X_train, X_test, y_train, y_test = train_test_split(

    X,
    y,
    test_size=0.2,
    random_state=42

)

# MODEL

rf = RandomForestClassifier(

    n_estimators=200,
    random_state=42

)

# TRAIN

rf.fit(X_train, y_train)

# PREDICT

preds = rf.predict(X_test)

# EVALUATE

accuracy = accuracy_score(
    y_test,
    preds
)

print("\nHiring Urgency Accuracy:")
print(accuracy)

print("\nClassification Report:")
print(
    classification_report(
        y_test,
        preds
    )
)

# SAVE MODEL

joblib.dump(
    rf,
    'hiring_urgency_model.pkl'
)

print("\nHiring Urgency Model Saved")

# =========================================================
# SALARY PREDICTION
# =========================================================

print("\nTraining Salary Prediction Model...")

salary_target = 'Average Salary'

salary_features = [

    'Hiring Score',
    'Company Hiring Volume',
    'Days Since Posted',
    'Skills Count'

]

X_salary = df[salary_features]

y_salary = df[salary_target]

# SPLIT

X_train_sal, X_test_sal, y_train_sal, y_test_sal = train_test_split(

    X_salary,
    y_salary,
    test_size=0.2,
    random_state=42

)

# MODEL

rf_reg = RandomForestRegressor(

    n_estimators=200,
    random_state=42

)

# TRAIN

rf_reg.fit(
    X_train_sal,
    y_train_sal
)

# PREDICT

salary_preds = rf_reg.predict(
    X_test_sal
)

# EVALUATE

mae = mean_absolute_error(
    y_test_sal,
    salary_preds
)

r2 = r2_score(
    y_test_sal,
    salary_preds
)

print("\nSalary Prediction MAE:")
print(mae)

print("\nSalary Prediction R2:")
print(r2)

# SAVE MODEL

joblib.dump(
    rf_reg,
    'salary_prediction_model.pkl'
)

print("\nSalary Prediction Model Saved")

# =========================================================
# HIGH SALARY PREDICTION
# =========================================================

print("\nTraining High Salary Prediction...")

median_salary = df[
    'Average Salary'
].median()

df['High Salary Job'] = (

    df['Average Salary']
    >= median_salary

).astype(int)

X_high = df[features]

y_high = df[
    'High Salary Job'
]

# SPLIT

X_train_h, X_test_h, y_train_h, y_test_h = train_test_split(

    X_high,
    y_high,
    test_size=0.2,
    random_state=42

)

# MODEL

high_salary_model = RandomForestClassifier(

    n_estimators=200,
    random_state=42

)

# TRAIN

high_salary_model.fit(
    X_train_h,
    y_train_h
)

# SAVE

joblib.dump(
    high_salary_model,
    'high_salary_model.pkl'
)

print("\nHigh Salary Model Saved")

# =========================================================
# SAVE CLEAN DATASET
# =========================================================

df.to_csv(
    'cleaned_recruitment_dataset.csv',
    index=False
)

print("\nCleaned Dataset Saved")

# =========================================================
# FINISHED
# =========================================================

print("\n===================================")
print("ALL MODELS TRAINED SUCCESSFULLY")
print("===================================")