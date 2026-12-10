
# Feature Extraction Module
# Extracts 10 features from each of the 4 simulated signal channels.

import numpy as np

def extract_features(signal_sample, sampling_rate=256):

    # Store all extracted features
    features = []

    # Process each channel separately
    for channel_signal in signal_sample:

        # 1. Mean
        mean_value = np.mean(channel_signal)

        # 2. Standard deviation
        std_value = np.std(channel_signal)

        # 3. Variance
        variance_value = np.var(channel_signal)

        # 4. Root Mean Square
        rms_value = np.sqrt(np.mean(channel_signal ** 2))

        # 5. Minimum value
        minimum_value = np.min(channel_signal)

        # 6. Maximum value
        maximum_value = np.max(channel_signal)

        # 7. Peak-to-peak value
        peak_to_peak = np.ptp(channel_signal)

        # 8. Zero-crossing rate
        zero_crossing_rate = np.mean(
            np.diff(np.signbit(channel_signal))
        )

        # 9. Dominant frequency
        fft_values = np.abs(np.fft.rfft(channel_signal))
        frequencies = np.fft.rfftfreq(
            len(channel_signal),
            d=1 / sampling_rate
        )

        dominant_frequency = frequencies[
            1 + np.argmax(fft_values[1:])
        ]

        # 10. Spectral centroid
        spectral_centroid = np.sum(
            frequencies * fft_values
        ) / (np.sum(fft_values) + 1e-10)

        # Add all 10 features
        features.extend([
            mean_value,
            std_value,
            variance_value,
            rms_value,
            minimum_value,
            maximum_value,
            peak_to_peak,
            zero_crossing_rate,
            dominant_frequency,
            spectral_centroid
        ])

    return features
