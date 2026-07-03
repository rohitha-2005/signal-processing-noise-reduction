import numpy as np
from filter_signal import moving_average_filter
from visualize import plot_signals

def main():
    # Generate time values
    time = np.linspace(0, 1, 1000)

    # Generate clean signal
    clean_signal = np.sin(2 * np.pi * 5 * time)

    # Generate random noise
    noise = np.random.normal(0, 0.5, len(time))

    # Add noise
    noisy_signal = clean_signal + noise

    # Filter the signal
    filtered_signal = moving_average_filter(noisy_signal)

    # Display graph
    plot_signals(time, clean_signal, noisy_signal, filtered_signal)

if __name__ == "__main__":
    main()