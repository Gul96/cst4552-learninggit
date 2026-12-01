
import socket
import pandas as pd
import json
import os

print("Intelligent IDS - Client Starting")

# Locate project directory
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Load testing dataset
test_path = os.path.join(BASE_DIR, "Datasets", "Test.csv")
test_data = pd.read_csv(test_path)

# Select one normal traffic record
normal_record = test_data[test_data["label"] == 1].iloc[0]

# Extract the 41 input features
traffic_features = normal_record.drop(
    labels=["label", "attack_type"]
)

# Convert features into a dictionary
traffic_data = traffic_features.astype(float).to_dict()

print("\nTraffic Record Selected")
print("Expected Category: Attack")
print("Number of Features:", len(traffic_data))

# Convert traffic data into JSON
json_data = json.dumps(traffic_data)

# Server connection details
HOST = "127.0.0.1"
PORT = 9999

# Create TCP socket
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

try:
    # Connect to IDS server
    client_socket.connect((HOST, PORT))

    print("\nConnected to IDS Server Successfully!")

    # Send traffic data
    client_socket.sendall(json_data.encode("utf-8"))

    print("Network Traffic Sent Successfully!")

    # Receive prediction
    response = client_socket.recv(1024).decode("utf-8")

    print("\nIDS Server Prediction:", response)

finally:
    client_socket.close()
    print("\nClient Disconnected")
