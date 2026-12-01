print("Intelligent IDS - Model Performance Analysis")

print("\nComparing Decision Tree, Random Forest and Neural Network models.")

print("\nAll models were evaluated using the same testing dataset.")


import pandas as pd
import os

print("Intelligent IDS - Model Performance Analysis")

print("\nComparing Decision Tree, Random Forest and Neural Network models.")

print("\nAll models were evaluated using the same testing dataset.")

# Set project directory
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Load model comparison results
results_path = os.path.join(BASE_DIR, "Results", "model_comparison.csv")

results = pd.read_csv(results_path)

# Display model performance results
print("\nModel Performance Results:")
print(results)

# Identify the best-performing model for each metric
print("\nBest Performing Model for Each Metric:")

metrics = ["Accuracy", "Precision", "Recall", "F1_Score"]

for metric in metrics:
    best_model = results.loc[results[metric].idxmax(), "Model"]
    best_score = results[metric].max()

    print(f"{metric}: {best_model} ({best_score:.4f})")

# Analyse false negatives
print("\nFalse Negative Analysis:")

for index, row in results.iterrows():
    print(f"{row['Model']}: {int(row['False_Negative'])} missed attacks")

# Challenges and Limitations

print("\nChallenges and Limitations:")

print("\n1. Low Attack Detection Recall:")
print("All three models achieved recall scores below 66%.")
print("This means some actual network attacks were incorrectly classified as normal traffic.")

print("\n2. False Negative Predictions:")
print("The models missed thousands of actual attacks.")
print("This is a significant concern for an Intrusion Detection System.")

print("\n3. Unseen Attack Categories:")
print("Some attack categories in the testing dataset were not present in the training dataset.")
print("This may affect the models' ability to generalise to unfamiliar attack patterns.")

print("\n4. Model Generalisation:")
print("The models may require further tuning and evaluation to improve their ability to detect different attack patterns.")

# Future Improvements

print("\nFuture Improvements:")

print("\n1. Hyperparameter Tuning:")
print("Optimise model parameters to improve detection performance.")

print("\n2. Improved Training Dataset:")
print("Include more diverse attack categories and network traffic patterns.")

print("\n3. Feature Engineering:")
print("Identify and select the most useful network traffic features.")

print("\n4. Neural Network Optimisation:")
print("Experiment with different network architectures, training methods and epochs.")

print("\n5. Real-Time Intrusion Detection:")
print("Integrate the trained models with a socket-based client-server system for network traffic classification.")