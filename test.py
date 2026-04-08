import numpy as np
from PIL import Image
import os

from functions import init


def star_trails_video_timelaps(input_folder: str, output_folder: str, n: int = 15):
    # Collect all JPEG files and sort them
    file_list, num_frames = init(input_folder, output_folder)

    def generate_frame(image_list: list[np.ndarray]):
        stack = image_list[0]

        for image in image_list:
            next_frame = np.array(image).astype(np.uint16)
            stack = np.maximum(stack, next_frame)  # cumulative maximum

        # Convert to 8-bit
        jpg_data = np.clip(stack, 0, 255).astype(np.uint8)
        jpg_image = Image.fromarray(jpg_data)

        # Save frame
        output_path = os.path.join(output_folder, f"frame_{i:05d}.jpg")
        jpg_image.save(output_path)
        print(f"Saved {output_path}")

    # ----- LOAD FIRST IMAGE -----
    img_list = []
    frame_num = 0
    for i, file_path in enumerate(file_list, start=1):
        img_list.append(np.array(Image.open(file_path)).astype(np.uint16))
        while len(img_list) > n:
            img_list.pop(0)

        if len(img_list) < n:
            continue

        stack = img_list[0]

        for image in img_list:
            next_frame = np.array(image).astype(np.uint16)
            stack = np.maximum(stack, next_frame)  # cumulative maximum

        # Convert to 8-bit
        jpg_data = np.clip(stack, 0, 255).astype(np.uint8)
        jpg_image = Image.fromarray(jpg_data)

        # Save frame
        frame_num += 1
        output_path = os.path.join(output_folder, f"frame_{frame_num:05d}.jpg")
        jpg_image.save(output_path)
        print(f"Saved {output_path}")

    print(f"Done! {num_frames} cumulative frames saved in {output_folder}")


if __name__ == '__main__':
    star_trails_video_timelaps('/home/pash/Desktop/test/rotated/', '/home/pash/Desktop/test/')

