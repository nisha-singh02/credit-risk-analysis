import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# ----------------------------
# LOAD DATA
# ----------------------------
df = pd.read_csv("output/predictions.csv")

print("Data Loaded for Analysis ✅")

# ----------------------------
# CREATE LABELS
# ----------------------------

df['risk_label'] = df['probability'].apply(
    lambda x: 'High Risk' if x >= 0.7 else ('Medium Risk' if x >= 0.4 else 'Low Risk')
)

df['loan_status_label'] = df['prediction'].map({1: 'Approved', 0: 'Rejected'})

# ----------------------------
# CREATE OUTPUT FOLDER
# ----------------------------
os.makedirs("analysis_output", exist_ok=True)

# ----------------------------
# 1. APPROVAL RATE
# ----------------------------
approval_rate = df['loan_status_label'].value_counts(normalize=True) * 100
print("\nApproval Rate (%):\n", approval_rate)

plt.figure()
approval_rate.plot(kind='pie', autopct='%1.1f%%')
plt.title("Loan Approval Rate")
plt.savefig("analysis_output/approval_rate.png")

# ----------------------------
# 2. INCOME VS RISK
# ----------------------------
plt.figure()
sns.scatterplot(
    x='applicant_income',
    y='probability',
    hue='risk_label',
    data=df
)
plt.title("Income vs Risk")
plt.savefig("analysis_output/income_vs_risk.png")

# ----------------------------
# 3. CREDIT HISTORY IMPACT
# ----------------------------
plt.figure()
sns.countplot(
    x='credit_history',
    hue='loan_status_label',
    data=df
)
plt.title("Credit History vs Loan Approval")
plt.savefig("analysis_output/credit_history.png")

# ----------------------------
# 4. RISK DISTRIBUTION
# ----------------------------
plt.figure()
sns.countplot(x='risk_label', data=df)
plt.title("Risk Distribution")
plt.savefig("analysis_output/risk_distribution.png")

# ----------------------------
# 5. PROBABILITY DISTRIBUTION
# ----------------------------
plt.figure()
sns.histplot(df['probability'], bins=20)
plt.title("Probability Distribution")
plt.savefig("analysis_output/probability_distribution.png")

# ----------------------------
# 6. CORRELATION HEATMAP
# ----------------------------
plt.figure()
sns.heatmap(df.corr(numeric_only=True), annot=True, cmap="coolwarm")
plt.title("Feature Correlation")
plt.savefig("analysis_output/correlation_heatmap.png")

print("\nAll charts saved in analysis_output folder ✅")