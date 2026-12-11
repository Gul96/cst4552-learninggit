
import socket
import joblib
import os
import json
import pandas as pd

print("Intelligent IDS - Server Starting")

# Get project directory
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Locate saved Decision Tree model
model_path = os.path.join(
    BASE_DIR,
    "Results",
    "Models",
    "decision_tree.pkl"
)

# Load trained model
model = joblib.load(model_path)

print("\nDecision Tree Model Loaded Successfully!")

# Get feature names
feature_names = model.feature_names_in_

print("Number of Features:", len(feature_names))
print("IDS Server Ready!")

# Server configuration
HOST = "127.0.0.1"
PORT = 9999

# Create TCP socket
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

try:
    server_socket.bind((HOST, PORT))
    server_socket.listen(1)

    print(f"\nIDS Server listening on {HOST}:{PORT}")
    print("Waiting for client connection...")

    # Accept client connection
    client_socket, client_address = server_socket.accept()

    with client_socket:
        print("\nClient Connected!")
        print("Client Address:", client_address)

        record_count = 0
        buffer = ""

        # Receive 10 records
        while record_count < 10:

            received_data = client_socket.recv(65536).decode("utf-8")

            if not received_data:
                break

            buffer += received_data

            # Process complete JSON records
            while "\n" in buffer and record_count < 10:

                json_data, buffer = buffer.split("\n", 1)

                if not json_data.strip():
                    continue

                try:
                    # Convert JSON into Python dictionary
                    traffic_data = json.loads(json_data)

                    # Convert data into DataFrame
                    traffic_df = pd.DataFrame(
                        [traffic_data],
                        columns=feature_names
                    )

                    # Predict traffic
                    prediction = model.predict(traffic_df)[0]

                    if prediction == 0:
                        result = "Normal Traffic"
                    else:
                        result = "Attack Detected"

                    record_count += 1

                    print("\nRecord Received:", record_count)
                    print("Traffic Analysis Result:", result)

                    # Send prediction to client
                    client_socket.sendall(
                        (result + "\n").encode("utf-8")
                    )

                except (json.JSONDecodeError, ValueError, KeyError) as error:
                    print("\nError processing traffic:", error)
                    client_socket.sendall(
                        b"Invalid traffic data\n"
                    )

        print("\nTotal Records Processed:", record_count)

finally:
    server_socket.close()
    print("\nIDS Server Closed")
