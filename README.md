# Shazam-like Music Recognition

A Python program that finds **where a short audio clip comes from inside a full song**, using the Fourier transform and a sliding-window similarity search. Built as a project for the **Signals and Systems** course at the German University in Cairo (GUC).

## How it works

1. **Load the song.** A `.wav` file is read with SciPy. Stereo audio is averaged into a single (mono) channel.
2. **Cut a clip.** A 5-second clip is taken from the song (by default starting at second 10).
3. **Move to the frequency domain.** The clip is transformed with the FFT, and only the magnitude of the positive frequencies is kept.
4. **Slide a window over the song.** A window the same length as the clip moves along the song in 0.1-second steps. Each window is transformed with the FFT as well.
5. **Compare spectra.** Each window's spectrum is compared with the clip's spectrum using **cosine similarity** (the normalised dot product).
6. **Pick the best match.** The window with the highest score is reported as the detected position of the clip.

## Plots produced

- The signal in the time domain
- The clip in the time domain
- The clip in the frequency domain
- Similarity score vs. time, with the actual and detected positions marked
- The original clip next to the detected segment

## Requirements

- Python 3
- NumPy
- SciPy
- Matplotlib

```bash
pip install numpy scipy matplotlib
```

## How to run

1. Put any `.wav` file in the same folder as the script and name it `song.wav`. The audio file is **not** included in this repository.
2. (Optional) To use a different file name, change it in `shazam.py`:
   ```python
   samplingfreq, songg = wavfile.read("song.wav")
   ```
3. Optionally change the clip settings:
   ```python
   start_time = 10      # where the clip starts, in seconds
   clip_duration = 5    # clip length, in seconds
   ```
4. Run:
   ```bash
   python shazam.py
   ```

The program prints the detected position and the best similarity score, then shows the plots.

## Example output

```
Sampling frequency: 44100 Hz
Signal length: ... samples
Detected position: 10.0 seconds
Best similarity score: 1.0
```

*(Values depend on your audio file.)*

## Concepts used

- Fourier transform (FFT) and the frequency spectrum
- Sampling frequency and the time axis
- Windowing
- Cosine similarity for signal matching

## Author

**Youmna Mahmoud**
BSc Computer Science and Engineering, German University in Cairo
[GitHub](https://github.com/youmnakamal)
