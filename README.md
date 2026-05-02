# 💳 Credit Risk Analysis & Prediction (End-to-End Analytics Project)

## 📌 Overview

This project demonstrates an end-to-end **Credit Risk Analysis pipeline** built using **PostgreSQL, Python, Machine Learning, and Data Visualization**.

The goal is to analyze loan applicant data, predict loan approval risk using a Logistic Regression model, and generate actionable business insights through visualizations.

---

## 🎯 Business Objective

* Identify high-risk loan applicants
* Understand key factors affecting loan approval
* Support data-driven decision-making in financial services

---

## 🛠️ Tech Stack

### 💻 Programming & Tools

* Python
* PostgreSQL (pgAdmin)
* Power BI / Tableau (for dashboard)

### 📊 Libraries Used

* pandas
* numpy
* scikit-learn
* psycopg2
* matplotlib
* seaborn

---

## 📂 Project Structure

```
credit-risk-analysis/
│
├── data/
│   └── loan_data.csv
│
├── python/
│   ├── 01_load_data.py
│   ├── 02_ml_model.py
│   ├── 03_load_ml_results.py
│   └── 04_analysis.py
│
├── output/
│   └── predictions.csv
│
├── analysis_output/
│   ├── approval_rate.png
│   ├── income_vs_risk.png
│   ├── credit_history.png
│   ├── risk_distribution.png
│   ├── probability_distribution.png
│   └── correlation_heatmap.png
│
├── sql/
│   └── schema.sql
│
└── README.md
```

---

## ⚙️ Project Workflow

### 1️⃣ Data Ingestion

* Loan dataset loaded from CSV
* Stored into PostgreSQL database

### 2️⃣ Data Processing

* Missing values handled
* Categorical variables encoded
* Feature selection performed

### 3️⃣ Machine Learning Model

* Model: Logistic Regression

* Features:

  * Applicant Income
  * Coapplicant Income
  * Loan Amount
  * Credit History

* Output:

  * Loan Approval Prediction
  * Probability Score (Risk Score)

---

## 📈 Model Performance

* Accuracy: **~79%**
* Balanced performance for approval prediction

---

## 📊 Key Insights

### 🔹 Credit History Impact

* Strongest predictor of loan approval
* Applicants with good credit history have significantly higher approval rates

### 🔹 Income vs Risk

* Lower income applicants show higher probability of default
* Income alone is not a decisive factor

### 🔹 Risk Segmentation

* Applicants categorized into:

  * High Risk
  * Medium Risk
  * Low Risk

### 🔹 Approval Trends

* Majority of approvals come from low-risk segment

---

## 📉 Visualizations

The project includes:

* Loan Approval Rate (Pie Chart)
* Income vs Risk (Scatter Plot)
* Credit History vs Approval (Stacked Bar Chart)
* Risk Distribution (Bar Chart)
* Probability Distribution (Histogram)
* Correlation Heatmap

---

## ▶️ How to Run

### Step 1: Install Dependencies

```
pip install pandas numpy scikit-learn psycopg2-binary matplotlib seaborn
```

### Step 2: Setup PostgreSQL

* Create database:

```
credit_risk_db
```

* Run SQL schema file

---

### Step 3: Run Scripts (in order)

```
python python/01_load_data.py
python python/02_ml_model.py
python python/03_load_ml_results.py
python python/04_analysis.py
```

---

## 📊 Dashboard (Power BI / Tableau)

* Interactive dashboard created using prediction data
* Includes KPI cards, risk segmentation, and approval trends

---

## 🚀 Key Learnings

* End-to-end data pipeline design
* SQL + Python integration
* Machine learning for business use-case
* Data storytelling with visualizations

---

## 💼 Why This Project Matters

This project simulates real-world **banking analytics use cases**, including:

* Credit risk assessment
* Customer segmentation
* Decision support systems

---

## 📬 Future Improvements

* Add advanced models (Random Forest, XGBoost)
* Deploy model as API
* Real-time dashboard integration
