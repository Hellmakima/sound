Spectrogram: A spectrogram is a visual representation of the spectrum of frequencies of a signal as it varies with time.

<!--gcc main.c -o main   -I/data/data/com.termux/files/usr/include   -L/data/data/com.termux/files/usr/lib -lavformat -lavcodec -lavutil-->

ffmpeg -i drops.mp3 -c:a pcm_s16le -ar 44100 -ac 1 drops.wav
ffmpeg -i input.mp3 -f s16le -acodec pcm_s16le -ac 1 -ar 44100 output.pcm
