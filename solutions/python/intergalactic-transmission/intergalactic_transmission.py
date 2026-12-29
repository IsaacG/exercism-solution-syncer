def transmit_sequence(message):
    total = 0
    if not message:
        return message
    for byte in message:
        total = total * 2 ** 8 + byte

    bits = f"{total:b}"
    while len(bits) % 8:
        bits = "0" + bits

    while len(bits) % 7 or len(bits) < 14:
        bits += "0"

    chunks = [bits[i:i + 7] for i in range(0, len(bits), 7)]
    parity = [chunk + ("1" if chunk.count("1") % 2 else "0") for chunk in chunks]
    out = [int(i, 2) for i in parity]
    return bytes(out)



def decode_message(message):
    if not message:
        return message

    if any(byte.bit_count() % 2 for byte in message):
        raise ValueError("wrong parity")
    bits = "".join(f"{i >> 1:07b}" for i in message)
    while len(bits) % 8 and bits.endswith("0"):
        bits = bits[:-1]
    chunks = [int(bits[i:i + 8], 2) for i in range(0, len(bits), 8)]
    return bytes(chunks)
