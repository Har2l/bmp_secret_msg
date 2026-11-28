# decoder.py - finds which method was used and pulls the secret message out of a BMP


def bits_to_byte(bits):
    # turns 8 bits back into one byte, e.g. [0,1,0,0,0,1,0,0] -> 0x44 ('D')
    new_byte = 0
    for bit in bits:
        new_byte = (new_byte << 1) | bit    # move everything left, add the new bit
    return new_byte


def read_stego(bmp):
    start = int.from_bytes(bmp[10:14], 'little')   # where the pixels start
    secret = b''
    for i in range(start, len(bmp) - 7, 8):        # every 8 color bytes hide 1 byte
        bits = []
        for j in range(8):
            bits.append(bmp[i + j] & 1)            # take the last bit of each byte
        byte = bits_to_byte(bits)
        if byte == 0:                              # \0 = end of the message
            break
        secret += bytes([byte])
    return secret


with open(input("BMP file to read: "), 'rb') as f:
    bmp = f.read()

size_in_header = int.from_bytes(bmp[2:6], 'little')   # bytes 2-5 = the real file size

if len(bmp) > size_in_header:          # file is bigger than it should be -> extra data at the end
    print("Method 1: message was added to the end of the file")
    secret = bmp[size_in_header:]
else:
    print("Method 2: message was hidden with steganography")
    secret = read_stego(bmp)

print("Secret message:", secret.decode(errors='replace'))
