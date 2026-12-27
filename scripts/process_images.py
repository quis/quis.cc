import piexif
from datetime import datetime, UTC
from tqdm import tqdm
from pathlib import Path
from wand.image import Image

yyyy_mm = datetime.now(UTC).strftime("%Y-%m")


def process_image(filename):
   
    with Image(filename=filename) as img:

        img.transform(resize="2400x2400")

        img.unsharp_mask(
            radius=0.9,
            sigma=0.25,
            amount=2.2,
            threshold=0,
        )

        img.format = "jpeg"
        img.compression_quality = 50

        output_filename = f"output/{yyyy_mm}-{filename.stem}.jpg"

        img.save(filename=output_filename)

        exif_tags = piexif.load(output_filename)
        exif_tags["GPS"] = {}
        piexif.insert(piexif.dump(exif_tags), output_filename)


for file in tqdm(sorted(Path("source").glob("*.*")), unit="photo", colour="#B4EDA1"):
    if file.stem.startswith("."):
        continue
    process_image(file)


