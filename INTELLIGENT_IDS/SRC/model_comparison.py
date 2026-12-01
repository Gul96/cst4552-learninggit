import pandas as pd
import matplotlib.pyplot as plt
import os

# Find the project folder
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Define CSV file path
results_path = os.path.join(
    BASE_DIR, "Results", "model_comparison.csv"
)

# Load model comparison results
results = pd.read_csv(results_path)

print("Model Comparison Data Loaded Successfully!")
print(results)

# Select performance metrics for comparison

metrics = [
    "Accuracy",
    "Precision",
    "Recall",
    "F1_Score"
]

print("\nPreparing Model Performance Comparison...")

# Create model comparison chart

results.set_index("Model")[metrics].plot(
    kind="bar",
    figsize=(10, 6)
)

plt.title("IDS Model Performance Comparison")
plt.xlabel("Machine Learning Models")
plt.ylabel("Performance Score")
plt.ylim(0, 1)

plt.xticks(rotation=0)
plt.legend(title="Evaluation Metrics")

plt.tight_layout()

# Create Graph folder if it does not exist

graph_dir = os.path.join(
    BASE_DIR, "Results", "Graph"
)

os.makedirs(graph_dir, exist_ok=True)

# Save comparison graph

graph_path = os.path.join(
    graph_dir, "model_performance_comparison.png"
)

plt.savefig(graph_path, dpi=300, bbox_inches="tight")

plt.close()

print("\nModel Comparison Graph Saved Successfully!")
print("Saved Location:", graph_path)