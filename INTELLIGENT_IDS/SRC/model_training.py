import pandas as pd
import os

print("Intelligent IDS - Machine Learning Started")

# Find the project folder
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Dataset paths
train_path = os.path.join(BASE_DIR, "Datasets", "Train.csv")
test_path = os.path.join(BASE_DIR, "Datasets", "Test.csv")

# Load datasets
train_data = pd.read_csv(train_path)
test_data = pd.read_csv(test_path)

print("\nDatasets Loaded Successfully")

# Separate input features (X) and target labels (y)
X_train = train_data.drop(columns=["label", "attack_type"])
y_train = train_data["label"]

X_test = test_data.drop(columns=["label", "attack_type"])
y_test = test_data["label"]

# Display dataset dimensions
print("\nTraining Features:", X_train.shape)
print("Training Labels:", y_train.shape)

print("\nTesting Features:", X_test.shape)
print("Testing Labels:", y_test.shape)

from sklearn.tree import DecisionTreeClassifier

# Create Decision Tree model
decision_tree = DecisionTreeClassifier(random_state=42)

# Train the model
print("\nTraining Decision Tree Model...")

decision_tree.fit(X_train, y_train)

print("Decision Tree Training Completed Successfully!")


from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report
)

# Make predictions using the testing dataset
y_pred_dt = decision_tree.predict(X_test)

# Evaluate the model
print("\nDecision Tree Evaluation")

print("Accuracy:", accuracy_score(y_test, y_pred_dt))
print("Precision:", precision_score(y_test, y_pred_dt, zero_division=0))
print("Recall:", recall_score(y_test, y_pred_dt, zero_division=0))
print("F1-score:", f1_score(y_test, y_pred_dt, zero_division=0))

# Display confusion matrix
print("\nConfusion Matrix:")
print(confusion_matrix(y_test, y_pred_dt))

# Display detailed classification report
print("\nClassification Report:")
print(classification_report(y_test, y_pred_dt, zero_division=0))

from sklearn.ensemble import RandomForestClassifier

# Create Random Forest model
random_forest = RandomForestClassifier(
    n_estimators=100,
    random_state=42,
    n_jobs=-1
)

# Train the model
print("\nTraining Random Forest Model...")

random_forest.fit(X_train, y_train)

print("Random Forest Training Completed Successfully!")

# Evaluate Random Forest Model

y_pred_rf = random_forest.predict(X_test)

print("\nRandom Forest Evaluation")

print("Accuracy:", accuracy_score(y_test, y_pred_rf))
print("Precision:", precision_score(y_test, y_pred_rf, zero_division=0))
print("Recall:", recall_score(y_test, y_pred_rf, zero_division=0))
print("F1-score:", f1_score(y_test, y_pred_rf, zero_division=0))

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, y_pred_rf))

print("\nClassification Report:")
print(classification_report(y_test, y_pred_rf, zero_division=0))
