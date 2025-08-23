import os
from PIL import Image

assets_dir = r"C:\Users\LENOVO\Pictures\PYTHON GAME ALNIF\zombie_game\assets"
for filename in os.listdir(assets_dir):
    if filename.endswith(".png"):
        path = os.path.join(assets_dir, filename)
        img = Image.open(path)
        if img.size != (32, 32):
            img = img.resize((32, 32), Image.Resampling.LANCZOS)
            img.save(path)
            print(f"{filename} redimensionné à 32x32.")
        else:
            print(f"{filename} déjà en 32x32.")
