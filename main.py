import struct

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
print(samples[:20])
print(min(samples))
print(max(samples))

