import matplotlib.pyplot as plt

def plot_signals(time, clean_signal, noisy_signal, filtered_signal):
    plt.figure(figsize=(12,6))

    plt.plot(time, clean_signal, label="Clean Signal", linewidth=2)
    plt.plot(time, noisy_signal, label="Noisy Signal", alpha=0.5)
    plt.plot(time, filtered_signal, label="Filtered Signal", linewidth=2)

    plt.title("Noise Reduction using Moving Average Filter")
    plt.xlabel("Time (seconds)")
    plt.ylabel("Amplitude")
    plt.legend()
    plt.grid(True)

    plt.savefig("images/filtered_signal.png")
    plt.show()