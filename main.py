import struct
import matplotlib.pyplot as plt
import numpy as np


f = open('drops.wav', 'rb')
raw = f.read()
f.close()

riff, size, wave = struct.unpack('<4sI4s', raw[:12])
# int.from_bytes( raw[4:8], "little")
print(size)

off = 12  # skip RIFF header

while off < len(raw):
    chunk_id, chunk_size = struct.unpack("<4sI", raw[off:off+8])

    print(chunk_id, chunk_size)

    if chunk_id == b"fmt ":
        fmt, channels, rate, byterate, align, bits = struct.unpack(
            "<HHIIHH",
            raw[off+8:off+24]
        )

    elif chunk_id == b"data":
        pcm = raw[off+8 : off+8+chunk_size]
        break

    off += 8 + chunk_size

print(f"""fmt:{fmt}
channels:{channels}
rate:{rate}
byterate:{byterate}
align:{align}
bits:{bits}
lenth(sec):{size/byterate}
off:{off}
""")

data_off = off + 8
pcm = raw[data_off:data_off+chunk_size]

samples = struct.unpack(f"<{len(pcm)//2}h", pcm)
print(f"{samples[:20]} sample ranging from {min(samples)} to {max(samples)}")

samples = struct.unpack(f"<{len(pcm)//2}h", pcm)

plt.plot(samples)
plt.title("drops.wav")
plt.xlabel("Sample")
plt.ylabel("Amplitude")
plt.savefig("waveform.png", dpi=300, bbox_inches="tight")
plt.close()

freqs = np.fft.rfft(samples)
mag = np.abs(freqs)

plt.plot(mag)
plt.xlabel("Frequency Bin")
plt.ylabel("Magnitude")
plt.savefig("fft.png", dpi=300, bbox_inches="tight")
plt.close()

# one third of the sample
# samples = samples[20000:len(samples)//3]
# plt.specgram(samples, Fs=44100)
# plt.xlabel("Time (s)")
# plt.ylabel("Frequency (Hz)")
# plt.colorbar(label="Intensity")
# plt.savefig("spectrogram.png", dpi=1000, bbox_inches="tight")
# plt.close()

plt.figure(figsize=(12, 6))
plt.specgram(samples, Fs=44100)
plt.axis("off")
plt.subplots_adjust(left=0, right=1, top=1, bottom=0)
plt.savefig("spectrogram_clean.png", dpi=1000, bbox_inches="tight", pad_inches=0)
plt.close()


