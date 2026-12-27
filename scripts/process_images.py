from tqdm import tqdm
from pathlib import Path
from wand.image import Image

def process_image(filename):
   
    with Image(filename=filename) as img:
        original_colorspace = img.colorspace

        # Move to Lab so sharpening targets lightness rather than RGB channels directly
        img.transform_colorspace("lab")

        img.transform(resize="2400x2400")

        img.unsharp_mask(
            radius=0.9,
            sigma=0.25,
            amount=2.2,
            threshold=0,
        )

        img.transform_colorspace(original_colorspace)
        img.format = "jpeg"
        img.compression_quality = 50

        img.save(filename=f"output/{filename.stem}.jpg")


for file in tqdm(sorted(Path("source").glob("*.*")), unit="photo", colour="#B4EDA1"):
    if file.stem.startswith("."):
        continue
    process_image(file)


