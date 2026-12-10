
# Signal Generation Module
# Generates simulated EEG-like signals for 25 communication commands.
# These are artificial signals, not real human EEG recordings.

import numpy as np

def generate_signal(command_id, sampling_rate=256, duration=2, seed=None):

    # Validate command ID
    if command_id < 1 or command_id > 25:
        raise ValueError("Command ID must be between 1 and 25.")

    # Initialize random number generator
    rng = np.random.default_rng(seed)

    # Calculate number of time points
    number_of_timepoints = sampling_rate * duration

    # Create time array
    time = np.arange(number_of_timepoints) / sampling_rate

    # Assign frequency based on command ID
    base_frequency = 5 + (command_id - 1) * 0.7

    # Add small frequency variation
    frequency = base_frequency + rng.normal(0, 0.12)

    # Generate four simulated channels
    channel_signals = []

    for channel in range(4):

        # Combine three frequency components
        signal = (
            1.0 * np.sin(2 * np.pi * frequency * time)
            + 0.5 * np.sin(2 * np.pi * (frequency + 4) * time)
            + 0.25 * np.sin(2 * np.pi * (frequency + 9) * time)
        )

        # Adjust channel amplitude
        signal = signal * (1 + 0.15 * channel)

        # Add random noise
        signal += rng.normal(
            0, 0.25, number_of_timepoints
        )

        # Add low-frequency drift
        signal += 0.1 * np.sin(2 * np.pi * 0.5 * time)

        channel_signals.append(signal)

    return np.array(channel_signals)
