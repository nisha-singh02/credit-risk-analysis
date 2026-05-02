import psycopg2
import pandas as pd
import os

# ----------------------------
# 1. LOAD CSV FILE
# ----------------------------
base_dir = os.path.dirname(os.path.dirname(__file__))
file_path = os.path.join(base_dir, "output", "predictions.csv")

df = pd.read_csv(file_path)

print("Predictions loaded ✅")
print("Columns:", df.columns)

# ----------------------------
# 2. CLEAN & FIX DATA TYPES
# ----------------------------

df = df.astype({
    'applicant_income': 'float',
    'coapplicant_income': 'float',
    'loan_amount': 'float',
    'credit_history': 'float',
    'prediction': 'int',
    'probability': 'float'
})

# ----------------------------
# 3. CONNECT TO POSTGRESQL
# ----------------------------
conn = psycopg2.connect(
    host="localhost",
    database="credit_risk_db",
    user="postgres",
    password="123"
)

cur = conn.cursor()

# ----------------------------
# 4. CREATE TABLE
# ----------------------------
cur.execute("""
CREATE TABLE IF NOT EXISTS credit_risk_predictions (
    id SERIAL PRIMARY KEY,
    applicant_income FLOAT,
    coapplicant_income FLOAT,
    loan_amount FLOAT,
    credit_history FLOAT,
    prediction INT,
    probability FLOAT
);
""")

# ----------------------------
# 5. INSERT DATA
# ----------------------------
for _, row in df.iterrows():
    cur.execute("""
        INSERT INTO credit_risk_predictions
        (applicant_income, coapplicant_income, loan_amount, credit_history, prediction, probability)
        VALUES (%s,%s,%s,%s,%s,%s)
    """, (
        float(row['applicant_income']),
        float(row['coapplicant_income']),
        float(row['loan_amount']),
        float(row['credit_history']),
        int(row['prediction']),
        float(row['probability'])
    ))

# ----------------------------
# 6. COMMIT & CLOSE
# ----------------------------
conn.commit()
cur.close()
conn.close()

print("ML results stored in PostgreSQL ✅")