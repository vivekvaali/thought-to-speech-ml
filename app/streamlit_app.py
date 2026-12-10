
# Thought-to-Speech: EEG-Inspired Assistive Communication
# Main Streamlit Application
#
# IMPORTANT:
# The ML mode uses simulated EEG-like signals.
# It does not decode actual human thoughts.

import streamlit as st

from src.signal_generation import generate_signal
from src.model_prediction import predict_command
from src.speech_output import generate_speech


# Page configuration
st.set_page_config(
    page_title="Thought-to-Speech",
    page_icon="🧠",
    layout="wide"
)

# Application title
st.title("🧠 Thought-to-Speech")
st.subheader("An EEG-Inspired Assistive Communication System")

st.info(
    "This is an educational prototype. "
    "Its machine learning demonstration uses simulated signals, "
    "not real EEG recordings or actual thought decoding."
)

# Communication categories and commands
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

# Choose application mode
mode = st.radio(
    "Choose a mode",
    ["Communication Mode", "Simulated ML Mode"],
    horizontal=True
)

st.divider()


# COMMUNICATION MODE
if mode == "Communication Mode":

    st.header("Communication Board")

    st.write(
        "Select a message to generate spoken audio."
    )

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

    if "selected_message" in st.session_state:

        selected_message = st.session_state.selected_message

        st.success(f"Selected message: {selected_message}")

        if st.button("🔊 Speak Message"):

            with st.spinner("Generating speech..."):

                audio_path = generate_speech(selected_message)

                with open(audio_path, "rb") as audio_file:
                    audio_bytes = audio_file.read()

                st.audio(audio_bytes, format="audio/mp3")


# SIMULATED MACHINE LEARNING MODE
else:

    st.header("Simulated ML Prediction")

    st.warning(
        "This mode generates artificial signals for a selected "
        "command. The selected command is used to create the "
        "simulation; this is not a real EEG input."
    )

    command_options = {}

    for category, messages in commands.items():

        for message in messages:
            command_options[message] = (
                list(command_options.keys()).__len__() + 1
            )

    selected_command = st.selectbox(
        "Choose a command for signal simulation",
        list(command_options.keys())
    )

    if st.button("Generate Signal and Predict"):

        command_id = command_options[selected_command]

        with st.spinner("Generating and classifying simulated signal..."):

            # Generate simulated signal
            simulated_signal = generate_signal(
                command_id,
                sampling_rate=256,
                duration=2
            )

            # Predict using trained Random Forest model
            predicted_id, predicted_message = predict_command(
                simulated_signal
            )

        st.success("Prediction completed!")

        st.write("### Model Prediction")

        st.metric(
            "Predicted Command ID",
            predicted_id
        )

        st.info(f"Predicted Message: {predicted_message}")

        if predicted_message == selected_command:
            st.success("Prediction matches the simulated command.")
        else:
            st.warning("Prediction differs from the simulated command.")

        if st.button("🔊 Speak Predicted Message"):
            with st.spinner("Generating speech..."):

                audio_path = generate_speech(predicted_message)

                with open(audio_path, "rb") as audio_file:
                    audio_bytes = audio_file.read()

                st.audio(audio_bytes, format="audio/mp3")


# Footer
st.divider()

st.caption(
    "Thought-to-Speech | Machine Learning | "
    "Simulated EEG-like Signal Classification | Text-to-Speech"
)
