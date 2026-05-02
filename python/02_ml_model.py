import os
from dotenv import load_dotenv
import pandas as pd
import psycopg2
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

# Load environment variables
load_dotenv()

DB_HOST = os.getenv("DB_HOST")
DB_NAME = os.getenv("DB_NAME")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_PORT = os.getenv("DB_PORT")
# ----------------------------
# CONNECT TO POSTGRESQL (SECURE)
# ----------------------------
conn = psycopg2.connect(
    host=DB_HOST,
    database=DB_NAME,
    user=DB_USER,
    password=DB_PASSWORD,
    port=DB_PORT
)
# ----------------------------
# 2. LOAD DATA
# ----------------------------
df = pd.read_sql("SELECT * FROM loan_applications", conn)

print("Data Loaded ✅")
print("Columns:", df.columns)

# ----------------------------
# 3. DATA CLEANING (SAFE)
# ----------------------------

# Fill numeric columns
df['loan_amount'] = df['loan_amount'].fillna(df['loan_amount'].median())
df['credit_history'] = df['credit_history'].fillna(1)
df['applicant_income'] = df['applicant_income'].fillna(df['applicant_income'].median())
df['coapplicant_income'] = df['coapplicant_income'].fillna(0)

# Fill categorical columns
df['gender'] = df['gender'].fillna('Male')
df['married'] = df['married'].fillna('No')
df['education'] = df['education'].fillna('Graduate')
df['self_employed'] = df['self_employed'].fillna('No')
df['loan_status'] = df['loan_status'].fillna('N')

# ----------------------------
# 4. ENCODING
# ----------------------------

df['gender'] = df['gender'].map({'Male': 1, 'Female': 0})
df['married'] = df['married'].map({'Yes': 1, 'No': 0})
df['education'] = df['education'].map({'Graduate': 1, 'Not Graduate': 0})
df['self_employed'] = df['self_employed'].map({'Yes': 1, 'No': 0})
df['loan_status'] = df['loan_status'].map({'Y': 1, 'N': 0})

# ----------------------------
# DEBUG CHECK
# ----------------------------
print("Dataset size after cleaning:", df.shape)

# ----------------------------
# 5. FEATURE SELECTION
# ----------------------------

X = df[['applicant_income', 'coapplicant_income', 'loan_amount', 'credit_history']]
y = df['loan_status']

# ----------------------------
# 6. TRAIN TEST SPLIT
# ----------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# ----------------------------
# 7. MODEL TRAINING
# ----------------------------

model = LogisticRegression(max_iter=200)
model.fit(X_train, y_train)

print("Model Trained ✅")

# ----------------------------
# 8. EVALUATION
# ----------------------------

y_pred = model.predict(X_test)

accuracy = accuracy_score(y_test, y_pred)
print(f"Model Accuracy: {accuracy:.2f}")

# ----------------------------
# 9. PREDICTIONS
# ----------------------------

df['prediction'] = model.predict(X)
df['probability'] = model.predict_proba(X)[:, 1]

# ----------------------------
# 10. SAVE OUTPUT
# ----------------------------

df.to_csv("output/predictions.csv", index=False)

print("Predictions saved to output/predictions.csv ✅")

# ----------------------------
# CLOSE CONNECTION
# ----------------------------
conn.close()