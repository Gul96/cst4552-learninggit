import pandas as pd
import os

print("Saving IDS Model Results...")

# Find the project folder
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Define results
results = {
    "Model": [
        "Decision Tree",
        "Random Forest",
        "Neural Network"
    ],

    "Accuracy": [
        0.7887242725,
        0.7706706884,
        0.7866394606
    ],

    "Precision": [
        0.9664739884,
        0.9662894000,
        0.9626340676
    ],

    "Recall": [
        0.6514454921,
        0.6187173693,
        0.6504324788
    ],

    "F1_Score": [
        0.7782898105,
        0.7543942993,
        0.7763206845
    ],

"True_Negative": [9421, 9434, 9387],
"False_Positive": [290, 277, 324],
"False_Negative": [4473, 4893, 4486],
"True_Positive": [8360, 7940, 8347]
}

# Create a DataFrame
results_df = pd.DataFrame(results)

# Save results to CSV
results_path = os.path.join(
    BASE_DIR, "Results", "model_comparison.csv"
)

results_df.to_csv(results_path, index=False)

print("\nModel Results Saved Successfully!")
print("File Location:", results_path)

print("\nModel Comparison:")
print(results_df)