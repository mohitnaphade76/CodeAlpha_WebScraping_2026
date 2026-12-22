
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("Task_3_Data_Visualization/superstore.csv")

# Dataset overview
print("First 5 Rows:")
print(df.head())

print("\nDataset Information:")
print(df.info())

print("\nTotal Sales:", df["Sales"].sum())
print("Total Profit:", df["Profit"].sum())

# 1. Sales by Category
plt.figure(figsize=(8, 5))
sns.barplot(data=df, x="Category", y="Sales", estimator="sum")
plt.title("Total Sales by Category")
plt.savefig("Task_3_Data_Visualization/sales_by_category.png")
plt.show()

# 2. Profit by Region
plt.figure(figsize=(8, 5))
sns.barplot(data=df, x="Region", y="Profit", estimator="sum")
plt.title("Total Profit by Region")
plt.savefig("Task_3_Data_Visualization/profit_by_region.png")
plt.show()

# 3. Sales Distribution
plt.figure(figsize=(8, 5))
sns.histplot(df["Sales"], bins=30, kde=True)
plt.title("Sales Distribution")
plt.savefig("Task_3_Data_Visualization/sales_distribution.png")
plt.show()

print("\nData Visualization completed successfully!")
