import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report
from textblob import TextBlob

# Data load
df = pd.read_csv('../Level_1/iris_cleaned.csv')

# ==========================================
# Task 1: Classification Modeling
# Predict Species
# ==========================================
print("--- TASK 1: CLASSIFICATION MODELING ---")
X = df[['sepal_length', 'sepal_width', 'petal_length', 'petal_width']]
y = df['species']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Logistic Regression
lr_model = LogisticRegression(max_iter=200)
lr_model.fit(X_train, y_train)
lr_preds = lr_model.predict(X_test)

print("Logistic Regression Accuracy:", accuracy_score(y_test, lr_preds))

# Random Forest
rf_model = RandomForestClassifier(random_state=42)
rf_model.fit(X_train, y_train)
rf_preds = rf_model.predict(X_test)

print("Random Forest Accuracy:", accuracy_score(y_test, rf_preds))
print("\nRandom Forest Report:\n", classification_report(y_test, rf_preds))

# ==========================================
# Task 3: Sentiment Analysis Example
# ==========================================
print("\n--- TASK 3: NLP SENTIMENT ANALYSIS ---")
sample_reviews = [
    "Codveda technology provides awesome learning environment!",
    "The data analytics internship tasks are very bad and boring.",
    "The experience is average, nothing special."
]

for review in sample_reviews:
    analysis = TextBlob(review)
    sentiment = "Positive" if analysis.sentiment.polarity > 0 else ("Negative" if analysis.sentiment.polarity < 0 else "Neutral")
    print(f"Review: '{review}' | Sentiment: {sentiment}")

print("\nLevel 3 Completed Successfully!")