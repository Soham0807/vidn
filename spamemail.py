# Practical 10: Email Spam Detection using Support Vector Machine (SVM)

# 1. Import libraries
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, precision_score, recall_score, confusion_matrix, classification_report
from sklearn.svm import SVC

# 2. Load dataset
data = pd.read_csv("es.csv")   # 'es.csv' contains email features and spam labels
print("Dataset loaded successfully")

# 3. Preprocess data
data = data.drop('Email No.', axis=1)  # Drop unnecessary column
X = data.drop('Prediction', axis=1)    # Features
y = data['Prediction']                 # Target (0 = Not Spam, 1 = Spam)

# 4. Split data (80% train, 20% test)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 5. Train SVM model
svm_model = SVC(gamma='auto')
svm_model.fit(X_train, y_train)

# 6. Predict and evaluate
y_pred = svm_model.predict(X_test)

accuracy = accuracy_score(y_test, y_pred)
precision = precision_score(y_test, y_pred)
recall = recall_score(y_test, y_pred)

# 7. Display results
print("\nModel Evaluation Metrics:")
print("Accuracy:", round(accuracy, 3))
print("Precision:", round(precision, 3))
print("Recall:", round(recall, 3))

print("\nConfusion Matrix:\n", confusion_matrix(y_test, y_pred))
print("\nClassification Report:\n", classification_report(y_test, y_pred))
