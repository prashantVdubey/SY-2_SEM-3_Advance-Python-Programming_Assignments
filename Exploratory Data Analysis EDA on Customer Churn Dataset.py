import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# 1. Create/Load sample Customer Churn dataset (with intentional missing values & duplicates)
data = {
    "CustomerID": [101, 102, 103, 104, 105, 106, 106],
    "Tenure_Months": [12, 24, np.nan, 36, 5, 48, 48],
    "Monthly_Charges": [50.0, 80.5, 65.0, np.nan, 95.0, 45.0, 45.0],
    "Contract": ["Month-to-Month", "One Year", "Month-to-Month", "Two Year", None, "Two Year", "Two Year"],
    "Churn": ["Yes", "No", "Yes", "No", "Yes", "No", "No"]
}
df = pd.DataFrame(data)
print("Raw Dataset:\n", df)

# 2. Data Cleaning: Remove duplicate rows
df = df.drop_duplicates()

# 3. Check & Handle Missing Values
print("\nMissing Values Before Cleaning:\n", df.isnull().sum())
df["Tenure_Months"] = df["Tenure_Months"].fillna(df["Tenure_Months"].median())
df["Monthly_Charges"] = df["Monthly_Charges"].fillna(df["Monthly_Charges"].mean())
df["Contract"] = df["Contract"].fillna(df["Contract"].mode()[0])

print("\nCleaned Dataset:\n", df)

# 4. Summary Statistics & Pattern Analysis
print("\nSummary Statistics:\n", df.describe())
print("\nAverage Monthly Charges by Churn Status:\n", df.groupby("Churn")["Monthly_Charges"].mean())

# 5. Visualization (Bar chart of Churn Counts)
churn_counts = df["Churn"].value_counts()
plt.figure(figsize=(6, 4))
churn_counts.plot(kind="bar", color=["steelblue", "salmon"])
plt.title("Customer Churn Distribution")
plt.xlabel("Churn")
plt.ylabel("Number of Customers")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()
