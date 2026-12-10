
# Model Prediction Module
# Loads the trained Random Forest model and predicts communication commands.

import os
import gzip
import joblib
import numpy as np
import pandas as pd

from src.feature_extraction import extract_features

# Get the project root directory
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Define model file paths
MODEL_PATH = os.path.join(
    BASE_DIR, "models", "random_forest_model.pkl.gz"
)

COMMANDS_PATH = os.path.join(
    BASE_DIR, "models", "communication_commands.pkl"
)

# Load the compressed Random Forest model
with gzip.open(MODEL_PATH, "rb") as model_file:
    model = joblib.load(model_file)

# Load communication commands
commands = joblib.load(COMMANDS_PATH)


def predict_command(signal_sample):

    # Extract the same 40 features used during training
    features = extract_features(signal_sample, sampling_rate=256)

    # Convert features into a DataFrame
    feature_names = [
        f"channel_{channel}_{feature}"
        for channel in range(1, 5)
        for feature in [
            "mean",
            "std",
            "variance",
            "rms",
            "minimum",
            "maximum",
            "peak_to_peak",
            "zero_crossing_rate",
            "dominant_frequency",
            "spectral_centroid"
        ]
    ]

    input_data = pd.DataFrame(
        [features],
        columns=feature_names
    )

    # Predict the command ID
    predicted_id = int(model.predict(input_data)[0])

    # Get the corresponding communication message
    predicted_message = commands[predicted_id]

    return predicted_id, predicted_message
