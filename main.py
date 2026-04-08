#!usr/bin/env python3
import argparse
import shutil

from functions import save_video
from oriantetion import fix_orientation
from growing_trails import growing_trails
from trails import star_trails
from moving_trails import moving_trails


def parse_args():
    parser = argparse.ArgumentParser(description="Create cumulative star-trail frames from JPEG images.")

    # ----- REQUIRED ARGUMENTS -----
    parser.add_argument("-i", "--input_folder", required=True, help="Folder containing input JPEG frames")
    parser.add_argument("-o", "--output_folder", required=True, help="Folder to save cumulative frames")
    parser.add_argument("-m", "--mode", required=True, choices=['rotate', 'trails', 'growing-trails', 'moving-trails'],
                        help="The mode to run the program in")

    # ----- OPTIONAL ARGUMENTS -----
    parser.add_argument("--keep_temps", action="store_true",
                        help="If set, the program will save temporary files instead of deleting them")
    parser.add_argument("--manual_orient", action="store_true",
                        help="If set and the mode isn't rotates the images")
    parser.add_argument("--window_size", default=15, type=int,
                        help="Set the window size on moving trails (default: 20)")

    # ----- OPTIONAL VIDEO SETTINGS -----
    parser.add_argument("--fps", type=int, default=24,
                        help="Frames per second for the output video (default: 24)")

    parser.add_argument("--crf", type=int, default=12,
                        help="FFmpeg CRF quality value (lower = better quality, default: 12)")

    return parser.parse_args()


def main():
    args = parse_args()

    input_folder = args.input_folder
    output_folder = args.output_folder

    if args.mode == "rotate":
        fix_orientation(input_folder, output_folder)
        return

    # rotate the files if necessary
    rotated_folder = input_folder
    frames_folder = input_folder + "frames/"
    if not args.manual_orient:
        rotated_folder += "rotated/"
        fix_orientation(input_folder, rotated_folder)

    # do the action of the selected mode
    if args.mode == "trails":
        star_trails(rotated_folder, output_folder)
    elif args.mode == "growing-trails":
        growing_trails(rotated_folder, frames_folder)
        save_video(frames_folder, output_folder, fps=args.fps, crf=args.crf)
    elif args.mode == "moving-trails":
        moving_trails(rotated_folder, frames_folder, window_size=args.window_size)
        save_video(frames_folder, output_folder, fps=args.fps, crf=args.crf)

    # delete the temp files if necessary
    if not args.keep_temps:
        shutil.rmtree(frames_folder)

        if not args.manual_orient:
            shutil.rmtree(rotated_folder)


if __name__ == '__main__':
    main()