import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

# Data load
df = pd.read_csv('../Level_1/iris_cleaned.csv')

# ==========================================
# Task 1: Simple Linear Regression
# Predict Petal Length based on Sepal Length
# ==========================================
print("--- TASK 1: REGRESSION ANALYSIS ---")
X = df[['sepal_length']]
y = df['petal_length']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = LinearRegression()
model.fit(X_train, y_train)

y_pred = model.predict(X_test)

print("Coefficients:", model.coef_[0])
print("Mean Squared Error (MSE):", mean_squared_error(y_test, y_pred))
print("R-squared (R2 Score):", r2_score(y_test, y_pred))

# Regression Plot
plt.figure(figsize=(6, 4))
plt.scatter(X_test, y_test, color='blue', label='Actual')
plt.plot(X_test, y_pred, color='red', linewidth=2, label='Regression Line')
plt.xlabel('Sepal Length')
plt.ylabel('Petal Length')
plt.title('Linear Regression: Sepal vs Petal Length')
plt.legend()
plt.savefig('regression_plot.png')
plt.show()

# ==========================================
# Task 3: K-Means Clustering
# ==========================================
print("\n--- TASK 3: K-MEANS CLUSTERING ---")
features = ['sepal_length', 'sepal_width', 'petal_length', 'petal_width']
X_cluster = df[features]

# Standardize
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X_cluster)

# Elbow Method
wcss = []
for i in range(1, 11):
    kmeans = KMeans(n_clusters=i, random_state=42, n_init=10)
    kmeans.fit(X_scaled)
    wcss.append(kmeans.inertia_)

plt.figure(figsize=(6, 4))
plt.plot(range(1, 11), wcss, marker='o')
plt.title('Elbow Method for Optimal K')
plt.xlabel('Number of Clusters')
plt.ylabel('WCSS')
plt.savefig('elbow_plot.png')
plt.show()

# Applying KMeans with K=3
kmeans = KMeans(n_clusters=3, random_state=42, n_init=10)
df['cluster'] = kmeans.fit_predict(X_scaled)

plt.figure(figsize=(6, 4))
sns.scatterplot(data=df, x='sepal_length', y='petal_length', hue='cluster', palette='viridis')
plt.title('K-Means Clusters (K=3)')
plt.savefig('kmeans_clusters.png')
plt.show()

print("Level 2 Completed Successfully!")