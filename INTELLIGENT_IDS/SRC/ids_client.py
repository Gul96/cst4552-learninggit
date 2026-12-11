
import socket
import pandas as pd
import json
import os

print("========== INTELLIGENT IDS CLIENT ==========")

# Locate project directory
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Load testing dataset
test_path = os.path.join(BASE_DIR, "Datasets", "Test.csv")
test_data = pd.read_csv(test_path)

# Randomly select 10 records
selected_records = test_data.sample(n=10)

# Server connection details
HOST = "127.0.0.1"
PORT = 9999

# Counters
correct_predictions = 0
normal_count = 0
attack_count = 0

# Create TCP socket
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

try:
    # Connect to IDS server
    client_socket.connect((HOST, PORT))

    print("\nConnected to IDS Server Successfully!")

    # Process selected records
    for record_index, selected_record in selected_records.iterrows():

        # Get actual category
        if selected_record["label"] == 0:
            actual_category = "Normal Traffic"
        else:
            actual_category = "Attack"

        # Extract 41 input features
        traffic_features = selected_record.drop(
            labels=["label", "attack_type"]
        )

        # Convert features into dictionary
        traffic_data = traffic_features.astype(float).to_dict()

        # Convert record into JSON
        json_data = json.dumps(traffic_data)

        print("\nSending record to server....")
        print("Selected Record:", record_index)

        # Send record to server
        client_socket.sendall(
            (json_data + "\n").encode("utf-8")
        )

        # Receive prediction
        response_data = b""

        while b"\n" not in response_data:
            part = client_socket.recv(1024)

            if not part:
                raise ConnectionError("Server disconnected.")

            response_data += part

        response, response_data = response_data.split(b"\n", 1)
        response = response.decode("utf-8")

        # Display classification result
        print("\n========== CLASSIFICATION RESULT ==========")

        print("Result             :", response)
        print("Actual Category    :", actual_category)
        print("Predicted Category :", response)

        # Count traffic categories
        if actual_category == "Normal Traffic":
            normal_count += 1
        else:
            attack_count += 1

        # Check prediction
        if actual_category == response:
            correct_predictions += 1
            print("Prediction Status  : CORRECT")
        else:
            print("Prediction Status  : INCORRECT")

        print("------------------------------------------")

    # Display final summary
    print("\n========== FINAL SUMMARY ==========")

    print("Total Records Sent :", len(selected_records))
    print("Normal Traffic     :", normal_count)
    print("Attack Traffic     :", attack_count)
    print("Correct Predictions:", correct_predictions)
    print("Incorrect Predictions:", 10 - correct_predictions)

except ConnectionRefusedError:
    print("\nConnection Failed!")
    print("Please start the IDS Server before running the client.")

except Exception as e:
    print("\nClient Error:", e)

finally:
    client_socket.close()
    print("\nClient Disconnected")
