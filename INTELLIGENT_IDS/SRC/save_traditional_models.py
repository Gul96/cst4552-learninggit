
import os
import joblib

print("Saving Traditional IDS Models...")

# Find the project folder
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Import trained models from model_training.py
from model_training import decision_tree, random_forest

# Create a folder to store trained models
models_dir = os.path.join(BASE_DIR, "Results", "Models")
os.makedirs(models_dir, exist_ok=True)

# Save Decision Tree
joblib.dump(
    decision_tree,
    os.path.join(models_dir, "decision_tree.pkl")
)

# Save Random Forest
joblib.dump(
    random_forest,
    os.path.join(models_dir, "random_forest.pkl")
)

print("\nTraditional models saved successfully!")
print("Saved location:", models_dir)
