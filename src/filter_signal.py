import numpy as np

def moving_average_filter(signal, window_size=10):
    """
    Apply a moving average filter to reduce noise.

    Parameters:
        signal (numpy array): Input noisy signal
        window_size (int): Number of samples to average

    Returns:
        numpy array: Filtered signal
    """
    kernel = np.ones(window_size) / window_size
    filtered_signal = np.convolve(signal, kernel, mode="same")
    return filtered_signal