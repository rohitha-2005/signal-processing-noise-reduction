from filter_signal import moving_average_filter
from visualize import plot_signals
import numpy as np

# Generate time values from 0 to 1 second
time = np.linspace(0, 1, 1000)

# Generate a clean sine wave (5 Hz)
clean_signal = np.sin(2 * np.pi * 5 * time)

# Generate random noise
noise = np.random.normal(0, 0.5, len(time))

# Add noise to the clean signal
noisy_signal = clean_signal + noise
filtered_signal = moving_average_filter(noisy_signal)
# Print sample values
print("First 10 values of the clean signal:")
print(clean_signal[:10])

print("\nFirst 10 values of the noisy signal:")
print(noisy_signal[:10])
plot_signals(time, clean_signal, noisy_signal, filtered_signal)