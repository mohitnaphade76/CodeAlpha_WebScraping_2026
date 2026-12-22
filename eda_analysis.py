
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("Task_2_EDA/titanic.csv")

# Basic information
print("First 5 Rows:")
print(df.head())

print("\nDataset Shape:")
print(df.shape)

print("\nDataset Information:")
df.info()

print("\nMissing Values:")
print(df.isnull().sum())

print("\nStatistical Summary:")
print(df.describe())

# Survival count
print("\nSurvival Count:")
print(df["survived"].value_counts())

# Survival visualization
sns.countplot(data=df, x="survived")
plt.title("Titanic Survival Count")
plt.xlabel("Survived (0 = No, 1 = Yes)")
plt.ylabel("Number of Passengers")
plt.savefig("Task_2_EDA/survival_count.png")
plt.show()

# Age distribution
sns.histplot(df["age"].dropna(), bins=20, kde=True)
plt.title("Age Distribution of Passengers")
plt.xlabel("Age")
plt.ylabel("Frequency")
plt.savefig("Task_2_EDA/age_distribution.png")
plt.show()

print("\nEDA completed successfully!")
