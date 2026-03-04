#!/usr/bin/env python3

import os
import glob
import os
import random
import argparse
parser = argparse.ArgumentParser(description="A script changes the wallpaper")

parser.add_argument("--folder", type=str, help="Folder containing wallpapers")

args = parser.parse_args()

# Set the working directory of the folder
wd = "/home/jebin/JB/Projects/wallpaper/"

def change_wallpaper_linux(image_path):
    # Use gsettings to change the wallpaper on GNOME-based systems
    command = f"gsettings set org.gnome.desktop.background picture-uri file://{image_path}"
    os.system(command)

if __name__ == "__main__":

    if args.folder:
        with open(wd + 'config.txt','w') as new_config_file:
            new_config_file.write(args.folder)
            new_config_file.write('\n')

    with open(wd + "config.txt") as config_file:
        line = config_file.readline()
        folder = line[:-1]

    wallpapers = glob.glob(folder + "*")


    image_path = random.choice(wallpapers)
    change_wallpaper_linux(image_path)
    print("Wallpaper changed successfully!")