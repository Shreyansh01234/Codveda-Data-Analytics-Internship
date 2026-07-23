import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ==========================================
# Task 1: Data Cleaning and Preprocessing
# ==========================================
print("--- TASK 1: DATA CLEANING ---")
df = pd.read_csv('iris.csv') # File load kar rahe hain

print("Original Shape:", df.shape)
print("\nMissing Values:\n", df.isnull().sum())

# Missing values handle karna (Jo completely null rows hain unhe drop kar rahe hain)
df_cleaned = df.dropna(how='all')

# Duplicates check & remove
print("\nDuplicates Count:", df_cleaned.duplicated().sum())
df_cleaned = df_cleaned.drop_duplicates()

print("Cleaned Data Shape:", df_cleaned.shape)

# Cleaned data save karna
df_cleaned.to_csv('iris_cleaned.csv', index=False)
print("Cleaned data 'iris_cleaned.csv' ke naam se save ho gayi hai.\n")

# ==========================================
# Task 2: Exploratory Data Analysis (EDA)
# ==========================================
print("--- TASK 2: EDA ---")
# Summary Statistics
print("Summary Statistics:\n", df_cleaned.describe())

# Correlation Matrix
num_cols = ['sepal_length', 'sepal_width', 'petal_length', 'petal_width']
corr = df_cleaned[num_cols].corr()
print("\nCorrelation Matrix:\n", corr)

# Heatmap Visualization
plt.figure(figsize=(6, 4))
sns.heatmap(corr, annot=True, cmap='Blues')
plt.title("Feature Correlation Heatmap")
plt.tight_layout()
plt.savefig("correlation_heatmap.png")
plt.show()

# Pairplot Visualization
sns.pairplot(df_cleaned, hue='species')
plt.savefig("iris_pairplot.png")
plt.show()

print("Level 1 Completed Successfully!")