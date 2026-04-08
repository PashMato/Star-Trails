import numpy as np
from PIL import Image
import os

from functions import init


def growing_trails(input_folder: str, output_folder: str):
    # Collect all JPEG files and sort them
    file_list, num_frames = init(input_folder, output_folder)

    # ----- LOAD FIRST IMAGE -----
    stack = np.array(Image.open(file_list[0])).astype(np.uint16)

    # ----- CUMULATIVE STACK LOOP -----
    for i, file_path in enumerate(file_list, start=1):
        if i > 1:
            next_frame = np.array(Image.open(file_path)).astype(np.uint16)
            stack = np.maximum(stack, next_frame)  # cumulative maximum

        # Convert to 8-bit
        jpg_data = np.clip(stack, 0, 255).astype(np.uint8)
        jpg_image = Image.fromarray(jpg_data)

        # Save frame
        output_path = os.path.join(output_folder, f"frame_{i:05d}.jpg")
        jpg_image.save(output_path)
        print(f"Saved {output_path}")

    print(f"Done! {num_frames} cumulative frames saved in {output_folder}")