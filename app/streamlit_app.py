
# STEP 12: STREAMLIT APPLICATION
# Thought-to-Speech: EEG-Inspired Assistive Communication
#
# Application modes:
# 1. Communication Mode
# 2. Simulated ML Mode
#
# IMPORTANT:
# ML mode uses artificial EEG-like signals.
# It does not read actual brain activity or decode real thoughts.


import os
import sys

import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


# --------------------------------------------------
# 1. PROJECT IMPORT CONFIGURATION
# --------------------------------------------------

PROJECT_ROOT = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)


# Import project modules
from src.signal_generation import generate_signal
from src.feature_extraction import extract_features
from src.model_prediction import predict_command
from src.speech_output import generate_speech


# --------------------------------------------------
# 2. PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Thought-to-Speech",
    page_icon="🧠",
    layout="wide"
)


# --------------------------------------------------
# 3. APPLICATION TITLE
# --------------------------------------------------

st.title("🧠 Thought-to-Speech")

st.subheader(
    "An EEG-Inspired Assistive Communication System"
)

st.info(
    "Educational prototype: The machine learning demonstration "
    "uses simulated signals, not real EEG recordings or actual "
    "thought decoding."
)


# --------------------------------------------------
# 4. COMMUNICATION COMMANDS
# --------------------------------------------------

commands = {
    "Basic Needs": [
        "I need water",
        "I am hungry",
        "I need food",
        "I need to use the restroom",
        "I need some rest"
    ],

    "Medical Assistance": [
        "I need help",
        "I am feeling pain",
        "I need a doctor",
        "Please call an ambulance",
        "I need my medicine"
    ],

    "Daily Communication": [
        "Good morning",
        "Good evening",
        "Yes",
        "No",
        "Please wait"
    ],

    "Emotions and Feelings": [
        "I am happy",
        "I am sad",
        "I am scared",
        "I am uncomfortable",
        "I am feeling better"
    ],

    "Family and Social Communication": [
        "I want to talk to my family",
        "Please call my mother",
        "Please call my father",
        "I need company",
        "Thank you"
    ]
}


# Create command-to-ID mapping
command_options = {}

command_id = 1

for category, messages in commands.items():

    for message in messages:

        command_options[message] = command_id
        command_id += 1


# --------------------------------------------------
# 5. INITIALIZE SESSION STATE
# --------------------------------------------------

session_defaults = {
    "selected_message": None,
    "communication_audio": None,
    "predicted_message": None,
    "predicted_id": None,
    "ml_audio": None,
    "simulated_signal": None,
    "feature_table": None,
    "expected_command": None,
    "expected_command_id": None
}

for key, value in session_defaults.items():

    if key not in st.session_state:
        st.session_state[key] = value


# --------------------------------------------------
# 6. SELECT APPLICATION MODE
# --------------------------------------------------

mode = st.radio(
    "Choose an application mode",
    [
        "Communication Mode",
        "Simulated ML Mode"
    ],
    horizontal=True
)

st.divider()


# --------------------------------------------------
# 7. COMMUNICATION MODE
# --------------------------------------------------

if mode == "Communication Mode":

    st.header("💬 Communication Board")

    st.write(
        "Select a message to generate spoken audio."
    )

    # Display communication categories
    for category, messages in commands.items():

        st.subheader(category)

        columns = st.columns(2)

        for index, message in enumerate(messages):

            with columns[index % 2]:

                if st.button(
                    message,
                    key=f"{category}_{index}",
                    use_container_width=True
                ):

                    st.session_state.selected_message = message
                    st.session_state.communication_audio = None

    # Display selected message
    if st.session_state.selected_message:

        selected_message = st.session_state.selected_message

        st.success(
            f"Selected message: {selected_message}"
        )

        if st.button("🔊 Speak Message"):

            try:

                with st.spinner("Generating speech..."):

                    audio_path = generate_speech(
                        selected_message
                    )

                    with open(audio_path, "rb") as audio_file:

                        st.session_state.communication_audio = (
                            audio_file.read()
                        )

                    os.remove(audio_path)

            except Exception as error:

                st.error(
                    f"Unable to generate speech: {error}"
                )

        # Display audio player
        if st.session_state.communication_audio:

            st.audio(
                st.session_state.communication_audio,
                format="audio/mp3"
            )


# --------------------------------------------------
# 8. SIMULATED MACHINE LEARNING MODE
# --------------------------------------------------

else:

    st.header("🧠 Simulated ML Prediction")

    st.warning(
        "This mode generates artificial signals for a selected "
        "command. The selected command is used to create the "
        "simulation. This is not a real EEG input."
    )

    selected_command = st.selectbox(
        "Choose a communication command",
        list(command_options.keys())
    )

    if st.button("Generate Signal and Predict"):

        try:

            with st.spinner(
                "Generating signal and classifying features..."
            ):

                # Get selected command ID
                command_id = command_options[selected_command]

                # Generate artificial four-channel signal
                simulated_signal = generate_signal(
                    command_id,
                    sampling_rate=256,
                    duration=2
                )

                # Extract 40 features
                feature_values = extract_features(
                    simulated_signal,
                    sampling_rate=256
                )

                # Define feature names
                feature_names = [
                    "Mean",
                    "Standard Deviation",
                    "Variance",
                    "RMS",
                    "Minimum",
                    "Maximum",
                    "Peak-to-Peak",
                    "Zero-Crossing Rate",
                    "Dominant Frequency",
                    "Spectral Centroid"
                ]

                # Arrange features into four channel rows
                feature_rows = [
                    feature_values[i * 10:(i + 1) * 10]
                    for i in range(4)
                ]

                feature_table = pd.DataFrame(
                    feature_rows,
                    columns=feature_names
                )

                feature_table.insert(
                    0,
                    "Channel",
                    [
                        "Channel 1",
                        "Channel 2",
                        "Channel 3",
                        "Channel 4"
                    ]
                )

                # Predict using trained Random Forest
                predicted_id, predicted_message = predict_command(
                    simulated_signal
                )

                # Save generated signal and results
                st.session_state.simulated_signal = simulated_signal

                st.session_state.feature_table = feature_table

                st.session_state.expected_command = selected_command

                st.session_state.expected_command_id = command_id

                st.session_state.predicted_id = predicted_id

                st.session_state.predicted_message = predicted_message

                st.session_state.ml_audio = None

        except Exception as error:

            st.error(
                f"Prediction failed: {error}"
            )


    # --------------------------------------------------
    # 9. DISPLAY GENERATED SIGNAL
    # --------------------------------------------------

    if st.session_state.simulated_signal is not None:

        st.divider()

        st.subheader("📈 Generated EEG-Inspired Signal")

        st.write(
            "The following graphs display the four-channel "
            "simulated signal generated for this demonstration."
        )

        st.caption(
            "Duration: 2 seconds | Sampling rate: 256 Hz | "
            "512 time points per channel"
        )

        signal = st.session_state.simulated_signal

        time = np.arange(
            signal.shape[1]
        ) / 256

        # Create four stacked waveform plots
        fig, axes = plt.subplots(
            4,
            1,
            figsize=(12, 8),
            sharex=True
        )

        for channel_index, ax in enumerate(axes):

            ax.plot(
                time,
                signal[channel_index],
                linewidth=0.8
            )

            ax.set_title(
                f"Channel {channel_index + 1}"
            )

            ax.set_ylabel("Amplitude")

            ax.grid(True, alpha=0.3)

        axes[-1].set_xlabel("Time (seconds)")

        fig.tight_layout()

        st.pyplot(
            fig,
            use_container_width=True
        )

        plt.close(fig)


        
    # --------------------------------------------------
    # 10. DISPLAY EXTRACTED FEATURES
    # --------------------------------------------------

    if st.session_state.simulated_signal is not None:

        st.divider()

        st.subheader("🔍 Extracted Signal Features")

        st.write(
            "Ten features are extracted from each of the four "
            "channels, producing 40 features for classification."
        )

        st.dataframe(
            st.session_state.feature_table,
            use_container_width=True,
            hide_index=True
        )

        feature_csv = st.session_state.feature_table.to_csv(index=False)

        st.download_button(
            label="Download Extracted Features (CSV)",
            data=feature_csv,
            file_name="extracted_signal_features.csv",
            mime="text/csv"
        )

        # --------------------------------------------------
        # 11. DISPLAY MACHINE LEARNING PREDICTION
        # --------------------------------------------------

        st.divider()

        st.subheader("🤖 Random Forest Prediction")

        st.success("Prediction completed!")

        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                "Expected Command ID",
                st.session_state.expected_command_id
            )

        with col2:
            st.metric(
                "Predicted Command ID",
                st.session_state.predicted_id
            )

        st.write(
            f"**Selected simulation command:** "
            f"{st.session_state.expected_command}"
        )

        st.info(
            f"**Predicted communication message:** "
            f"{st.session_state.predicted_message}"
        )

        if (
            st.session_state.predicted_message
            == st.session_state.expected_command
        ):
            st.success(
                "The prediction matches the simulated command."
            )
        else:
            st.warning(
                "The prediction differs from the simulated command."
            )

        # --------------------------------------------------
        # 12. SPEECH OUTPUT
        # --------------------------------------------------

        st.divider()

        st.subheader("🔊 Speech Output")

        st.write(
            "Convert the predicted communication message "
            "into slower English speech."
        )

        if st.button("🔊 Speak Predicted Message"):

            try:
                with st.spinner("Generating speech..."):

                    audio_path = generate_speech(
                        st.session_state.predicted_message
                    )

                    with open(audio_path, "rb") as audio_file:
                        st.session_state.ml_audio = audio_file.read()

                    os.remove(audio_path)

            except Exception as error:
                st.error(
                    f"Unable to generate speech: {error}"
                )

        if st.session_state.ml_audio:
            st.audio(
                st.session_state.ml_audio,
                format="audio/mp3"
            )


# --------------------------------------------------
# 13. APPLICATION FOOTER
# --------------------------------------------------

st.divider()

st.caption(
    "Thought-to-Speech | Machine Learning | "
    "Simulated EEG-like Signal Classification | "
    "Feature Extraction | Text-to-Speech"
)
