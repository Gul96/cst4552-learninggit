
import socket
import joblib
import os

print("Intelligent IDS - Server Starting")

# Get project directory
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Locate the saved Decision Tree model
model_path = os.path.join(
    BASE_DIR,
    "Results",
    "Models",
    "decision_tree.pkl"
)

# Load the trained model
model = joblib.load(model_path)

print("\nDecision Tree Model Loaded Successfully!")

# Get the feature names expected by the model
feature_names = model.feature_names_in_

print("Number of Features:", len(feature_names))
print("IDS Server Ready!")


# Server Network Configuration


import json
import pandas as pd

# Server Network Configuration

HOST = "127.0.0.1"
PORT = 9999

# Create TCP socket
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server_socket.bind((HOST, PORT))
server_socket.listen(1)

print(f"\nIDS Server listening on {HOST}:{PORT}")
print("Waiting for client connection...")

# Accept client connection
client_socket, client_address = server_socket.accept()

print("\nClient Connected!")
print("Client Address:", client_address)

try:
    # Receive traffic data from client
    received_data = client_socket.recv(65536).decode("utf-8")

    # Convert JSON data into Python data
    traffic_data = json.loads(received_data)

    # Convert traffic data into a DataFrame
    traffic_df = pd.DataFrame([traffic_data], columns=feature_names)

    # Predict traffic using Decision Tree
    prediction = model.predict(traffic_df)[0]

    if prediction == 0:
        result = "Normal Traffic"
    else:
        result = "Attack Detected"

    print("\nTraffic Analysis Result:", result)

    # Send prediction back to client
    client_socket.sendall(result.encode("utf-8"))

except (json.JSONDecodeError, ValueError, KeyError) as error:
    print("\nError processing traffic:", error)
    client_socket.sendall(b"Invalid traffic data")

finally:
    client_socket.close()
    server_socket.close()
    print("\nIDS Server Closed")
