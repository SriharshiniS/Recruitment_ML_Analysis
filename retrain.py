import pandas as pd
# =====================================================

# CREATE FEATURES

df['salary_avg'] = (
    df['Salary Min'] + df['Salary Max']
) / 2

# SIMPLE FEATURE SET

features = [
    'Salary Min',
    'Salary Max',
    'Hiring Score',
    'Company Hiring Volume',
    'Days Since Posted',
    'salary_avg'
]

X = df[features]

y = df['Hiring Urgency']

# HANDLE MISSING VALUES

X = X.fillna(0)

# =====================================================
# SPLIT DATA
# =====================================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# =====================================================
# TRAIN MODEL
# =====================================================

print('Training Model...')

model = RandomForestClassifier(
    n_estimators=200,
    random_state=42
)

model.fit(X_train, y_train)

# =====================================================
# SAVE MODEL
# =====================================================

joblib.dump(
    model,
    'models/hiring_urgency_model.pkl'
)

print('Model Retrained Successfully')
