# Shazam-like music recognition

A project I made for my Signals and Systems course at the German University in Cairo. You give the program a short clip that was cut from a song, and it tells you where in the full song that clip comes from. It does this by comparing frequency spectra instead of raw waveforms, so most of the work is done with the Fourier transform.

## How it works

The song is read from a .wav file with `scipy.io.wavfile`. If the file is stereo, the two channels are averaged into one and the samples are converted to floats.

A 5 second clip is then cut out of the song, starting at second 10 by default. Both numbers are variables at the top of the script (`start_time` and `clip_duration`).

The clip is turned into a spectrum with `np.fft.fft`. I only keep the first half of the result, which is the positive frequencies, and I take the magnitude, so the phase is thrown away. Throwing the phase away makes the comparison less sensitive to small shifts in time. The frequency axis comes from `np.fft.fftfreq`.

After that, a window with the same length as the clip slides over the whole song in steps of 0.1 seconds. Every window gets the same treatment (FFT, positive half, magnitude), and its spectrum is compared to the clip's spectrum with cosine similarity, which is the dot product divided by the product of the two norms. A score of 1 means the two spectra have exactly the same shape. The window with the highest score is the detected position of the clip. Since the windows are 0.1 seconds apart, that is also the resolution of the answer.

## What you get

The script prints the sampling frequency, the number of samples, the clip length, the detected position and the best similarity score. It also shows these plots:

- the first 5 seconds of the song in the time domain
- the clip in the time domain
- the clip's magnitude spectrum
- similarity score against time, with the real position (green) and the detected position (red) marked
- the original clip above the detected segment

## Running it

You need Python 3 with numpy, scipy and matplotlib:

```
pip install numpy scipy matplotlib
```

I did not include the audio file. Put any .wav file in the same folder, name it `song.wav` (or change the name in the `wavfile.read` line), then run:

```
python shazam.py
```

Each plot opens in its own window and the script waits until you close it, so close them one by one to see the next one.

## Limitations

The clip is cut from the same file it is searched in, so the correct window should score almost exactly 1. That shows the method works, but it is not the same as recognising a song from a recording. The program only reads .wav files.

A magnitude spectrum over a whole 5 second window tells you which frequencies are present, but not when they happen inside the window, so two different parts of a song with a similar sound can get similar scores. Real Shazam works on spectrogram peaks instead, which is a lot more robust. It is also slow on long songs, because a full FFT is computed for every window.
