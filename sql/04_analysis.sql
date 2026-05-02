-- Default rate
SELECT 
    COUNT(*) AS total,
    SUM(CASE WHEN loan_status = 'N' THEN 1 ELSE 0 END) AS defaults,
    ROUND(
        SUM(CASE WHEN loan_status = 'N' THEN 1 ELSE 0 END)::decimal / COUNT(*),
        2
    ) AS default_rate
FROM loan_applications;

-- Income vs default
SELECT 
    CASE 
        WHEN applicant_income < 3000 THEN 'Low'
        WHEN applicant_income BETWEEN 3000 AND 6000 THEN 'Medium'
        ELSE 'High'
    END AS income_bucket,
    COUNT(*) AS total,
    SUM(CASE WHEN loan_status = 'N' THEN 1 ELSE 0 END) AS defaults
FROM loan_applications
GROUP BY income_bucket;