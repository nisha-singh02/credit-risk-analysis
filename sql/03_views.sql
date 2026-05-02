CREATE OR REPLACE VIEW risk_view AS
SELECT *,
    CASE 
        WHEN applicant_income < 3000 AND credit_history = 0 THEN 'HIGH RISK'
        WHEN applicant_income BETWEEN 3000 AND 6000 THEN 'MEDIUM RISK'
        ELSE 'LOW RISK'
    END AS risk_category
FROM loan_applications;