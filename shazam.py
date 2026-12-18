import numpy as np
import matplotlib.pyplot as plt
from scipy.io import wavfile

samplingfreq, songg = wavfile.read("song.wav")

if songg.ndim == 2:
    songg = songg.mean(axis=1)

songg = songg.astype(float)

 
print("Sampling frequency:", samplingfreq, "Hz")
print("Signal length:", len(songg), "samples")
 

 
time_axis = np.arange(len(songg)) / samplingfreq

 
plt.figure(figsize=(12,4))
plt.plot(time_axis[:samplingfreq * 5], songg[:samplingfreq * 5])

plt.title("Full Signal - Time Domain")
plt.xlabel("Time (seconds)")
plt.ylabel("Amplitude")

plt.show()

 
start_time = 10
clip_duration = 5

 
start_sample = int(start_time * samplingfreq)
end_sample = int((start_time + clip_duration) * samplingfreq)

 
clip = songg[start_sample:end_sample]

print("\nClip length:", len(clip))
print("Original clip position:", start_time)
 
clip_timeaxis = np.arange(len(clip)) / samplingfreq

 
plt.figure(figsize=(10,3))
plt.plot(clip_timeaxis, clip)

plt.title("Clip - Time Domain")
plt.xlabel("Time (seconds)")
plt.ylabel("Amplitude")

plt.show()

 
def fft(x, sampling_freq):

    N = len(x)

    fft_result = np.fft.fft(x)

    magnitude = np.abs(fft_result[:N//2])

    freq = np.fft.fftfreq(N, d=1/sampling_freq)[:N//2]

    return freq, magnitude


freqs, clip_magnitude = fft(clip, samplingfreq)
 
plt.figure(figsize=(10,3))
plt.plot(freqs, clip_magnitude)

plt.title("Clip - Frequency Domain")
plt.xlabel("Frequency (Hz)")
plt.ylabel("Magnitude")

plt.show()

 
clip_length = len(clip)

step_size = int(0.1 * samplingfreq)

similarity_scores = []
positions_in_time = []

for start in range(0, len(songg) - clip_length, step_size):

    end = start + clip_length

    window = songg[start:end]

    _, window_magnitude = fft(window, samplingfreq)

    dot_product = np.dot(clip_magnitude, window_magnitude)

    norm = np.linalg.norm(clip_magnitude) * np.linalg.norm(window_magnitude)

    if norm != 0:
        score = dot_product / norm
    else:
        score = 0

    similarity_scores.append(score)

    positions_in_time.append(start / samplingfreq)

similarity_scores = np.array(similarity_scores)

positions_in_time = np.array(positions_in_time)

 
best_index = np.argmax(similarity_scores)

best_time = positions_in_time[best_index]

best_score = similarity_scores[best_index]

print("Detected position:", round(best_time, 2), "seconds")
print("Best similarity score:", round(best_score, 4))

 
plt.figure(figsize=(12,4))

plt.plot(positions_in_time, similarity_scores)

plt.axvline(
    x=start_time,
    color='green',
    linestyle='--',
    label='Actual Position'
)

plt.axvline(
    x=best_time,
    color='red',
    linestyle='--',
    label='Detected Position'
)

plt.title("Similarity Score vs Time")
plt.xlabel("Time (seconds)")
plt.ylabel("Similarity Score")

plt.legend()

plt.show()
 
detected_start_sample = int(best_time * samplingfreq)

detected_segment = songg[
    detected_start_sample : detected_start_sample + clip_length
]

detected_time_axis = np.arange(len(detected_segment)) / samplingfreq


plt.figure(figsize=(12,5))

plt.subplot(2,1,1)
plt.plot(clip_timeaxis, clip, color='blue')

plt.title("Original Clip")
plt.xlabel("Time (seconds)")
plt.ylabel("Amplitude")

plt.subplot(2,1,2)
plt.plot(detected_time_axis, detected_segment, color='purple')

plt.title("Detected Segment")
plt.xlabel("Time (seconds)")
plt.ylabel("Amplitude")

plt.tight_layout()

plt.show()