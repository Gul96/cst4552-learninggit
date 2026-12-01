import pandas as pd
import numpy as np
import os
import torch
import torch.nn as nn
import torch.optim as optim

from sklearn.preprocessing import StandardScaler
import joblib

from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
from sklearn.metrics import confusion_matrix, classification_report

print("Intelligent IDS - Neural Network Started")

# Find the project folder
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Dataset paths
train_path = os.path.join(BASE_DIR, "Datasets", "Train.csv")
test_path = os.path.join(BASE_DIR, "Datasets", "Test.csv")

# Load datasets
train_data = pd.read_csv(train_path)
test_data = pd.read_csv(test_path)

print("\nDatasets Loaded Successfully")

print("Training Dataset:", train_data.shape)
print("Testing Dataset:", test_data.shape)

# Separate input features and target labels

X_train = train_data.drop(columns=["label", "attack_type"])
y_train = train_data["label"]

X_test = test_data.drop(columns=["label", "attack_type"])
y_test = test_data["label"]

print("\nFeatures and Labels Separated Successfully")

print("Training Features:", X_train.shape)
print("Training Labels:", y_train.shape)

print("Testing Features:", X_test.shape)
print("Testing Labels:", y_test.shape)

# Feature Scaling

scaler = StandardScaler()

# Fit scaler on training data and transform it
X_train_scaled = scaler.fit_transform(X_train)

# Transform testing data using the same scaler
X_test_scaled = scaler.transform(X_test)

print("\nFeature Scaling Completed Successfully!")

print("Scaled Training Data:", X_train_scaled.shape)
print("Scaled Testing Data:", X_test_scaled.shape)

# Convert data into PyTorch tensors

X_train_tensor = torch.tensor(X_train_scaled, dtype=torch.float32)
y_train_tensor = torch.tensor(y_train.values, dtype=torch.float32).reshape(-1, 1)

X_test_tensor = torch.tensor(X_test_scaled, dtype=torch.float32)
y_test_tensor = torch.tensor(y_test.values, dtype=torch.float32).reshape(-1, 1)

print("\nPyTorch Tensor Conversion Completed!")

print("Training Feature Tensor:", X_train_tensor.shape)
print("Training Label Tensor:", y_train_tensor.shape)

print("Testing Feature Tensor:", X_test_tensor.shape)
print("Testing Label Tensor:", y_test_tensor.shape)

# Define Neural Network Architecture

class IDSNeuralNetwork(nn.Module):

    def __init__(self):
        super(IDSNeuralNetwork, self).__init__()

        self.network = nn.Sequential(
            nn.Linear(41, 64),
            nn.ReLU(),

            nn.Linear(64, 32),
            nn.ReLU(),

            nn.Linear(32, 1),
            nn.Sigmoid()
        )

    def forward(self, x):
        return self.network(x)


# Create Neural Network Model

model = IDSNeuralNetwork()

print("\nNeural Network Architecture Created Successfully!")

print(model)

# Define Loss Function and Optimiser

criterion = nn.BCELoss()

optimizer = optim.Adam(
    model.parameters(),
    lr=0.001
)

print("\nLoss Function and Optimiser Configured Successfully!")

# Train the Neural Network

epochs = 20

print("\nNeural Network Training Started")

for epoch in range(epochs):

    # Set model to training mode
    model.train()

    # Forward pass
    outputs = model(X_train_tensor)

    # Calculate loss
    loss = criterion(outputs, y_train_tensor)

    # Clear previous gradients
    optimizer.zero_grad()

    # Backpropagation
    loss.backward()

    # Update model weights
    optimizer.step()

    print(f"Epoch [{epoch + 1}/{epochs}], Loss: {loss.item():.4f}")

print("\nNeural Network Training Completed Successfully!")

# Evaluate Neural Network

model.eval()

with torch.no_grad():

    # Generate predictions
    test_outputs = model(X_test_tensor)

    # Convert probabilities into binary predictions
    y_pred_nn = (test_outputs >= 0.5).float()

# Convert tensors into NumPy arrays
y_pred_nn = y_pred_nn.numpy().flatten()
y_test_np = y_test_tensor.numpy().flatten()

print("\nNeural Network Evaluation")

print("Accuracy:", accuracy_score(y_test_np, y_pred_nn))
print("Precision:", precision_score(y_test_np, y_pred_nn, zero_division=0))
print("Recall:", recall_score(y_test_np, y_pred_nn, zero_division=0))
print("F1-score:", f1_score(y_test_np, y_pred_nn, zero_division=0))

print("\nConfusion Matrix:")
print(confusion_matrix(y_test_np, y_pred_nn))

print("\nClassification Report:")
print(classification_report(y_test_np, y_pred_nn, zero_division=0))

model.eval()


# Save Neural Network Model

models_dir = os.path.join(BASE_DIR, "Results", "Models")

# Create Models folder if it does not exist
os.makedirs(models_dir, exist_ok=True)

# Save trained model parameters
model_path = os.path.join(models_dir, "neural_network.pth")

torch.save(model.state_dict(), model_path)

print("\nNeural Network Model Saved Successfully!")
print("Saved Location:", model_path)

# Save Feature Scaler

scaler_path = os.path.join(models_dir, "scaler.pkl")

joblib.dump(scaler, scaler_path)

print("\nFeature Scaler Saved Successfully!")
print("Saved Location:", scaler_path)
