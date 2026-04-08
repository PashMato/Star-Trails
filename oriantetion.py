import numpy as np
from PIL import Image, ImageOps
import os
import argparse

from functions import init


def fix_orientation(input_folder: str, output_folder: str):
    file_list, file_num = init(input_folder, output_folder)

    # Load first image to get target size
    with Image.open(file_list[0]) as img:
        img = ImageOps.exif_transpose(img)  # ensure first image is upright
        target_size = img.size  # (width, height)

    # Process all images
    for file_path in file_list:
        with Image.open(file_path) as img:
            # Rotate according to EXIF automatically
            img = ImageOps.exif_transpose(img)

            # Ensure same size as first image (aspect ratio preserved)
            if img.size != target_size:
                img = img.resize(target_size, Image.LANCZOS)

            # Save fixed image
            filename = os.path.basename(file_path)
            output_path = os.path.join(output_folder, filename)
            img.save(output_path)
            print(f"Saved fixed image: {output_path}")

    print("All images rotated according to EXIF and resized to match first frame!")


if __name__ == '__main__':
    # ----- COMMAND LINE INTERFACE -----
    parser = argparse.ArgumentParser(description="Fix JPEG image orientation based on EXIF data.")
    parser.add_argument("-i", "--input_folder", help="Folder containing input JPEG images")
    parser.add_argument("-o", "--output_folder", help="Folder to save fixed images")
    args = parser.parse_args()

    input_folder = args.input_folder
    output_folder = args.output_folder

    fix_orientation(input_folder, output_folder)
