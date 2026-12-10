
# Speech Output Module
# Converts communication messages into slower, clear English speech.

from gtts import gTTS
import tempfile
import os


def generate_speech(message, language="en"):

    # Check that the message is not empty
    if not message or not message.strip():
        raise ValueError("Speech message cannot be empty.")

    # Generate slower English speech for clearer pronunciation
    speech = gTTS(
        text=message.strip(),
        lang=language,
        slow=True
    )

    # Save generated speech to a temporary MP3 file
    with tempfile.NamedTemporaryFile(
        suffix=".mp3",
        delete=False
    ) as audio_file:

        audio_path = audio_file.name

    speech.save(audio_path)

    return audio_path
