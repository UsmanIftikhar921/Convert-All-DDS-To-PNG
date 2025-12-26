# Batch DDS to PNG Converter

A small script that converts a batch of '.dds' texture files into '.png' images using Microsoft's **Texconv**.
I built this to automate a portion of my modding of game texture assets.

## Features
- Recursively finds all '.dds' files that are located in the input root.
- Converts each found '.dds' file into a '.png' file by running texconv.exe as a subprocess.
- **Mirrors the input folder structure** for simplicity and preventing same filename collisions.
- Creates missing output folders automatically, all you need to do is provide the expected output path.

<h1>Requirements</h1>

- [Texconv.exe](https://github.com/microsoft/DirectXTex/wiki/texconv)
- [Python 3.10](https://www.python.org/downloads/release/python-3100/) (I have not tested anything below 3.10, so use at your own risk)

# How To Run
1) Open **convert_all_dds_to_png.py**. You need to provide the program with 3 paths:
    - IN_ROOT: Base folder where all the subfolders which contain the .dds files are [This folder must exist]
    - OUT_ROOT: Output folder where all the converted .png files go [This folder will be created if it does not exist]
    - TEXCONV_PATH: Path to the Texconv Executable File [This file must exist]
  - *Note: I reccomend givng absolute paths for simplicity*
2) Run the program and it will find all .dds files inside of IN_ROOT (including subfolders), and convert them to .png files using Texconv
  
# Languages useds

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
