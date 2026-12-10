
# STEP 12: STREAMLIT APPLICATION
# Thought-to-Speech: EEG-Inspired Assistive Communication
#
# This application has two modes:
# 1. Communication Mode: Select a message and convert it into speech.
# 2. Simulated ML Mode: Generate an artificial signal and classify it.
#
# IMPORTANT:
# The ML mode uses simulated EEG-like signals.
# It does not read actual brain activity or decode real thoughts.


import os
import sys
import streamlit as st

# Add the project root directory to Python's import path
PROJECT_ROOT = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

# Import project modules
from src.signal_generation import generate_signal
from src.model_prediction import predict_command
from src.speech_output import generate_speech



# --------------------------------------------------
# 1. PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Thought-to-Speech",
    page_icon="🧠",
    layout="wide"
)


# --------------------------------------------------
# 2. APPLICATION TITLE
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
# 3. COMMUNICATION COMMANDS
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


# Create a command-to-ID mapping
command_options = {}

command_id = 1

for category, messages in commands.items():

    for message in messages:

        command_options[message] = command_id
        command_id += 1


# --------------------------------------------------
# 4. INITIALIZE SESSION STATE
# --------------------------------------------------

if "selected_message" not in st.session_state:
    st.session_state.selected_message = None

if "communication_audio" not in st.session_state:
    st.session_state.communication_audio = None

if "predicted_message" not in st.session_state:
    st.session_state.predicted_message = None

if "predicted_id" not in st.session_state:
    st.session_state.predicted_id = None

if "ml_audio" not in st.session_state:
    st.session_state.ml_audio = None


# --------------------------------------------------
# 5. SELECT APPLICATION MODE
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
# 6. COMMUNICATION MODE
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
# 7. SIMULATED MACHINE LEARNING MODE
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
                "Generating and classifying simulated signal..."
            ):

                # Get the selected command ID
                command_id = command_options[selected_command]

                # Generate artificial signal
                simulated_signal = generate_signal(
                    command_id,
                    sampling_rate=256,
                    duration=2
                )

                # Predict the command using Random Forest
                predicted_id, predicted_message = predict_command(
                    simulated_signal
                )

                # Save prediction in session state
                st.session_state.predicted_id = predicted_id

                st.session_state.predicted_message = (
                    predicted_message
                )

                st.session_state.ml_audio = None

        except Exception as error:

            st.error(
                f"Prediction failed: {error}"
            )

    # Display prediction outside the button condition
    # so it remains visible after Streamlit reruns.

    if st.session_state.predicted_message:

        st.success("Prediction completed!")

        st.metric(
            "Predicted Command ID",
            st.session_state.predicted_id
        )

        st.info(
            f"Predicted Message: "
            f"{st.session_state.predicted_message}"
        )

        if (
            st.session_state.predicted_message
            == selected_command
        ):

            st.success(
                "Prediction matches the simulated command."
            )

        else:

            st.warning(
                "Prediction differs from the simulated command."
            )

        # Speech button is outside the prediction button
        if st.button("🔊 Speak Predicted Message"):

            try:

                with st.spinner("Generating speech..."):

                    audio_path = generate_speech(
                        st.session_state.predicted_message
                    )

                    with open(audio_path, "rb") as audio_file:

                        st.session_state.ml_audio = (
                            audio_file.read()
                        )

            except Exception as error:

                st.error(
                    f"Unable to generate speech: {error}"
                )

        # Display generated audio
        if st.session_state.ml_audio:

            st.audio(
                st.session_state.ml_audio,
                format="audio/mp3"
            )


# --------------------------------------------------
# 8. APPLICATION FOOTER
# --------------------------------------------------

st.divider()

st.caption(
    "Thought-to-Speech | Machine Learning | "
    "Simulated EEG-like Signal Classification | "
    "Text-to-Speech"
)
