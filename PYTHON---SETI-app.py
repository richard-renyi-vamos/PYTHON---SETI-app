import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import find_peaks

# ----------------------------
# Simulate signal
# ----------------------------
fs = 1000  # sample rate
t = np.linspace(0, 1, fs)
noise = np.random.normal(0, 1, fs)

# Create "alien signal" - a sine wave + noise
signal_freq = 50  # Hz
alien_signal = np.sin(2 * np.pi * signal_freq * t) + noise

# ----------------------------
# Signal Analysis
# ----------------------------
peaks, _ = find_peaks(alien_signal, height=2)  # detect strong signals

# ----------------------------
# Visualization
# ----------------------------
plt.figure(figsize=(12,5))
plt.plot(t, alien_signal, label="Received Signal", alpha=0.7)
plt.plot(t[peaks], alien_signal[peaks], "rx", label="Detected Peaks")
plt.xlabel("Time (s)")
plt.ylabel("Amplitude")
plt.title("SETI Signal Analysis")
plt.legend()
plt.show()

# ----------------------------
# Reporting
# ----------------------------
if len(peaks) > 0:
    print(f"🔍 Possible extraterrestrial signal detected at {len(peaks)} points!")
else:
    print("📡 No unusual signals detected (just cosmic noise).")
