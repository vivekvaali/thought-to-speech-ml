
# Speech Output Module
# Converts communication text into spoken audio using gTTS.

from gtts import gTTS
import os
import tempfile


def generate_speech(message, language="en"):

    # Check whether the message is empty
    if not message or not message.strip():
        raise ValueError("Speech message cannot be empty.")

    # Convert text into speech
    speech = gTTS(
        text=message,
        lang=language,
        slow=False
    )

    # Create a temporary MP3 file
    with tempfile.NamedTemporaryFile(
        suffix=".mp3",
        delete=False
    ) as audio_file:

        audio_path = audio_file.name

    # Save generated speech
    speech.save(audio_path)

    return audio_path
