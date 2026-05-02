import os
from dotenv import load_dotenv
import pandas as pd
import psycopg2

# ----------------------------
# LOAD ENV VARIABLES
# ----------------------------
load_dotenv()

DB_HOST = os.getenv("DB_HOST")
DB_NAME = os.getenv("DB_NAME")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_PORT = os.getenv("DB_PORT")

# ----------------------------
# LOAD DATASET
# ----------------------------
df = pd.read_csv("data/data_loan.csv")

# ----------------------------
# CONNECT TO POSTGRESQL
# ----------------------------
conn = psycopg2.connect(
    host=DB_HOST,
    database=DB_NAME,
    user=DB_USER,
    password=DB_PASSWORD,
    port=DB_PORT
)

print("Connected to DB ✅")

cur = conn.cursor()

# Insert data
for _, row in df.iterrows():
    cur.execute("""
        INSERT INTO loan_applications 
        (gender, married, education, applicant_income, loan_amount, credit_history, loan_status)
        VALUES (%s,%s,%s,%s,%s,%s,%s)
    """, (
        row['Gender'],
        row['Married'],
        row['Education'],
        row['ApplicantIncome'],
        row['LoanAmount'],
        row['Credit_History'],
        row['Loan_Status']
    ))

conn.commit()
cur.close()
conn.close()

print("Data loaded successfully")