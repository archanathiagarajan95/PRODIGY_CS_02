from PIL import Image

def encrypt_image(input_path, output_path, key):
    img = Image.open(input_path)
    pixels = img.load()

    for i in range(img.width):
        for j in range(img.height):
            r, g, b = pixels[i, j][:3]
            pixels[i, j] = ((r + key) % 256, (g + key) % 256, (b + key) % 256)

    img.save(output_path)

def decrypt_image(input_path, output_path, key):
    img = Image.open(input_path)
    pixels = img.load()

    for i in range(img.width):
        for j in range(img.height):
            r, g, b = pixels[i, j][:3]
            pixels[i, j] = ((r - key) % 256, (g - key) % 256, (b - key) % 256)

    img.save(output_path)

choice = input("Encrypt or Decrypt (e/d): ").lower()
input_file = input("Input image path: ")
output_file = input("Output image path: ")
key = int(input("Enter key: "))

if choice == "e":
    encrypt_image(input_file, output_file, key)
    print("Image encrypted successfully!")
else:
    decrypt_image(input_file, output_file, key)
    print("Image decrypted successfully!")
