import os
import glob
import subprocess


def init(input_folder: str, output_folder: str) -> tuple[list[str], int]:
    # Collect all JPEG files and sort them
    file_list = sorted(glob.glob(os.path.join(input_folder, "*.JPG")) +
                       glob.glob(os.path.join(input_folder, "*.jpg")))

    num_frames = len(file_list)
    if num_frames == 0:
        raise ValueError(f"No JPG files found in {input_folder}")

    # Create output folder
    os.makedirs(output_folder, exist_ok=True)

    return file_list, num_frames


def save_video(input_folder: str, output_file: str, fps: int = 24, crf: int = 12) -> None:
    input_pattern = os.path.join(input_folder, "frame_%05d.jpg")
    output_file = os.path.splitext(output_file)[0] + ".mp4"  # make sure we have the .JPG at the end

    command = [
        "ffmpeg",
        "-framerate", str(fps),
        "-i", input_pattern,
        "-c:v", "libx264",
        "-crf", str(crf),
        "-pix_fmt", "yuv420p",
        f"{output_file}"
    ]

    subprocess.run(command, check=True)

    print(f"Saved {output_file}")
