import os
from PIL import Image

input_dir = "assets/images"
size = (32, 32)

for filename in os.listdir(input_dir):
    if filename.lower().endswith((".png", ".jpg", ".jpeg", ".bmp", ".gif")):
        input_path = os.path.join(input_dir, filename)
        img = Image.open(input_path)
        img = img.resize(size, Image.LANCZOS)
    img.save(input_path)  # Remplace l'image originale
    print(f"{filename} -> resized to {size} and replaced original")
