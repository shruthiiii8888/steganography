from PIL import Image

def encode_image(image_path, secret_message, output_path):
    img = Image.open(image_path)
    encoded = img.copy()
    width, height = img.size
    binary_message = ''.join([format(ord(i), "08b") for i in secret_message]) + '1111111111111110'  # Delimiter
    data_index = 0
    
    for y in range(height):
        for x in range(width):
            pixel = list(img.getpixel((x, y)))
            for n in range(3):  # RGB channels
                if data_index < len(binary_message):
                    pixel[n] = pixel[n] & ~1 | int(binary_message[data_index])
                    data_index += 1
            encoded.putpixel((x, y), tuple(pixel))
            if data_index >= len(binary_message):
                break
        if data_index >= len(binary_message):
            break
            
    encoded.save(output_path)
    print("Message encoded successfully!")

def decode_image(image_path):
    img = Image.open(image_path)
    width, height = img.size
    binary_data = ""
    
    for y in range(height):
        for x in range(width):
            pixel = list(img.getpixel((x, y)))
            for n in range(3):
                binary_data += str(pixel[n] & 1)
    
    all_bytes = [binary_data[i:i+8] for i in range(0, len(binary_data), 8)]
    message = ""
    for byte in all_bytes:
        char = chr(int(byte, 2))
        if message[-1:] + char == '\u000f':  # Delimiter check
            break
        message += char
    return message

# Example usage:
encode_image("input_image.png", "Hello, this is a secret message!", "encoded_image.png")
secret = decode_image("encoded_image.png")
print("Decoded message:", secret)
