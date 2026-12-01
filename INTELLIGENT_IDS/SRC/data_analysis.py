import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

print("Intelligent IDS - Data Analysis Started")

# Find the project folder automatically
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Dataset file paths
train_path = os.path.join(BASE_DIR, "Datasets", "Train.csv")
test_path = os.path.join(BASE_DIR, "Datasets", "Test.csv")

# Load datasets
train_data = pd.read_csv(train_path)
test_data = pd.read_csv(test_path)

# Display dataset information
print("\nTraining Dataset Information")
print("Rows:", train_data.shape[0])
print("Columns:", train_data.shape[1])

print("\nTesting Dataset Information")
print("Rows:", test_data.shape[0])
print("Columns:", test_data.shape[1])

# Display the first 5 rows of training data
print("\nFirst 5 rows of Training Dataset:")
print(train_data.head())

# Display all column names
print("\nDataset Columns:")
print(train_data.columns.tolist())

# Check for missing values
print("\nMissing Values:")
print(train_data.isnull().sum().sum())

# Analyse normal and attack traffic

print("\nTraining Dataset - Traffic Distribution")

train_counts = train_data["label"].value_counts()

print("Normal Traffic:", train_counts.get(0, 0))
print("Attack Traffic:", train_counts.get(1, 0))


print("\nTesting Dataset - Traffic Distribution")

test_counts = test_data["label"].value_counts()

print("Normal Traffic:", test_counts.get(0, 0))
print("Attack Traffic:", test_counts.get(1, 0))

# Plot normal vs attack traffic

labels = ["Normal", "Attack"]

train_values = [
    train_counts.get(0, 0),
    train_counts.get(1, 0)
]

test_values = [
    test_counts.get(0, 0),
    test_counts.get(1, 0)
]

x = range(len(labels))
width = 0.35

plt.figure(figsize=(8, 5))

plt.bar(
    [i - width/2 for i in x],
    train_values,
    width,
    label="Training Data"
)

plt.bar(
    [i + width/2 for i in x],
    test_values,
    width,
    label="Testing Data"
)

plt.xticks(list(x), labels)
plt.ylabel("Number of Records")
plt.title("Normal vs Attack Traffic Distribution")
plt.legend()

plt.tight_layout()

# Create the graphs folder if it does not exist
graph_folder = os.path.join(BASE_DIR, "Results", "Graph")
os.makedirs(graph_folder, exist_ok=True)

# Save graph
graph_path = os.path.join(
    graph_folder, "traffic_distribution.png"
)

plt.savefig(graph_path)
plt.show()

print("\nGraph saved successfully:", graph_path)
# Generate descriptive statistics
print("\nDescriptive Statistics - Training Dataset")

statistics = train_data.describe()

print(statistics)

# Save descriptive statistics
statistics_path = os.path.join(
    BASE_DIR, "Results", "descriptive_statistics.csv"
)

statistics.to_csv(statistics_path)

print("\nDescriptive statistics saved successfully:", statistics_path)

# Generate correlation heatmap
print("\nGenerating Correlation Heatmap...")

# Calculate correlation between numerical features
correlation = train_data.drop(
    columns=["attack_type"]
).corr()

# Create heatmap
plt.figure(figsize=(18, 14))

sns.heatmap(
    correlation,
    cmap="coolwarm",
    linewidths=0.1
)

plt.title("Correlation Heatmap of Network Traffic Features")
plt.tight_layout()

# Save heatmap
heatmap_path = os.path.join(
    graph_folder, "correlation_heatmap.png"
)

plt.savefig(heatmap_path)
plt.show()

print("\nCorrelation heatmap saved successfully:", heatmap_path)

# Analyse attack category distribution
print("\nTraining Dataset - Attack Category Distribution")

attack_counts = train_data["attack_type"].value_counts()

print(attack_counts)

# Create attack category graph
plt.figure(figsize=(12, 7))

attack_counts.plot(kind="bar")

plt.title("Attack Category Distribution in Training Dataset")
plt.xlabel("Attack Category")
plt.ylabel("Number of Records")
plt.xticks(rotation=45, ha="right")

plt.tight_layout()

# Save graph
attack_graph_path = os.path.join(
    graph_folder, "attack_category_distribution.png"
)

plt.savefig(attack_graph_path)
plt.show()

print("\nAttack category graph saved successfully:", attack_graph_path)

# Analyse attack category distribution in testing dataset
print("\nTesting Dataset - Attack Category Distribution")

test_attack_counts = test_data["attack_type"].value_counts()

print(test_attack_counts)

# Create testing attack category graph
plt.figure(figsize=(12, 7))

test_attack_counts.plot(kind="bar")

plt.title("Attack Category Distribution in Testing Dataset")
plt.xlabel("Attack Category")
plt.ylabel("Number of Records")
plt.xticks(rotation=45, ha="right")

plt.tight_layout()

# Save testing attack category graph
test_attack_graph_path = os.path.join(
    graph_folder, "test_attack_category_distribution.png"
)

plt.savefig(test_attack_graph_path)
plt.close()

print(
    "\nTesting attack category graph saved successfully:",
    test_attack_graph_path
)
