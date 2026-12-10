
# Trained Machine Learning Models

This folder contains the trained machine learning model and communication-command mapping used in the Thought-to-Speech project.

## Files

### 1. random_forest_model.pkl

- Contains the trained Random Forest classification model.
- Trained using simulated EEG-like signals.
- Uses 40 extracted signal features from four channels.
- Predicts one of the 25 predefined communication commands.

### 2. communication_commands.pkl

- Contains the mapping between numerical class IDs and communication messages.
- Stores all 25 predefined communication commands.
- Used to convert model predictions into readable messages.

## Model Evaluation

The Random Forest model achieved:

- 100% accuracy on the original synthetic test split.
- 95.2% accuracy on a fresh simulated-sample test.

These results apply only to the synthetic signal-generation setup. They do not demonstrate recognition of actual brain activity or unrestricted human thoughts.

## Usage

Both files are loaded by the Streamlit application to perform simulated signal classification and display the corresponding communication message.

**Note:** These are project-generated model artifacts. Only load trusted model files.
