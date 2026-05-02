CREATE TABLE loan_applications (
    id SERIAL PRIMARY KEY,
    loan_id VARCHAR(50),
    gender VARCHAR(10),
    married VARCHAR(10),
    dependents VARCHAR(10),
    education VARCHAR(20),
    self_employed VARCHAR(10),
    applicant_income INT,
    coapplicant_income FLOAT,
    loan_amount FLOAT,
    loan_term FLOAT,
    credit_history FLOAT,
    property_area VARCHAR(20),
    loan_status VARCHAR(5)
);