# encoder.py - hides a secret message inside a BMP picture
#
# Method 1: add the message AFTER the end of the picture.
#           BMP viewers ignore it -> picture looks the same, but the file gets bigger.
# Method 2: steganography - put the message in the LAST BIT of every color byte.
#           File size stays the same, the picture changes so little you can't see it.


def data_to_bits(data):
    # turns bytes into a list of bits, e.g. 'D' (0x44) -> [0,1,0,0,0,1,0,0]
    bits = []
    for byte in data:
        for j in range(7, -1, -1):          # from the left bit (7) to the right bit (0)
            bits.append((byte >> j) & 1)
    return bits


def set_final_bit(my_byte, bit):
    # erase the last bit of the byte, then put our bit there
    return (my_byte & 0b11111110) | bit


def hide_append(bmp, secret):
    # the header says how big the picture is, viewers stop reading there
    return bmp + secret


def hide_stego(bmp, secret):
    start = int.from_bytes(bmp[10:14], 'little')   # bytes 10-13 = where the pixels start
    bits = data_to_bits(secret + b'\0')            # \0 marks the end of the message

    if len(bits) > len(bmp) - start:
        print("The message is too long for this picture")
        return None

    bmp = bytearray(bmp)                           # bytearray = bytes we can change
    for i in range(len(bits)):
        bmp[start + i] = set_final_bit(bmp[start + i], bits[i])
    return bytes(bmp)


src = input("BMP file to hide the message in: ")
dst = input("Name of the new BMP file: ")
if not dst.lower().endswith('.bmp'):   # add .bmp if the user didn't type it
    dst = dst + '.bmp'
secret = input("Secret message: ").encode()
method = input("Method (1 = add to end of file, 2 = steganography): ")

with open(src, 'rb') as f:
    bmp = f.read()

if method == '1':
    new_bmp = hide_append(bmp, secret)
else:
    new_bmp = hide_stego(bmp, secret)

if new_bmp:
    with open(dst, 'wb') as f:
        f.write(new_bmp)
    print("Done! Message hidden in", dst)
