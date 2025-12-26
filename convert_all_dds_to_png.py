# Code by UsmanIftikhar921

# HOW TO USE:
# - You need to provide the program with 3 paths: 
#   - IN_ROOT: Base folder where all the subfolders which contain the .dds files are [This folder must exist]
#   - OUT_ROOT: Output folder where all the converted .png files go [This folder will be created if it does not exist]
#   - TEXCONV_PATH: Path to the Texconv Executable File [This file must exist]
# - I reccomend givng absolute paths for simplicity
# - Run the program and it will find all .dds files inside of IN_ROOT (including subfolders), and convert them to .png files using Texconv

from pathlib import Path
import subprocess

# SET PATHS HERE:
IN_ROOT = Path(r"D:\Games\Inazuma Eleven Victory Road Modding\EDITING MODS\Anime Hissatsu Text\data\dx11\menu\220_img\telop_waza\en")
OUT_ROOT = Path(r"D:\Games\Inazuma Eleven Victory Road Modding\PNGCache\telop_waza\en")
TEXCONV_PATH = Path(r"D:\Games\Inazuma Eleven Victory Road Modding\Tools\texconv.exe")

# DON'T EDIT BELOW THIS LINE:
# ----------------------------------------------------------
def convert_dds_to_png(dds_path: Path)->None:
    '''
        Converts one dds file into a png file by using Texconv.
        Output goes to OUT_ROOT and mirroring the folder structure.
    '''

    # Find Output Directory
    relative_dir = dds_path.parent.relative_to(IN_ROOT) # Tells you what the path is from IN_ROOT to the parent folder of the dds file.
    output_dir = OUT_ROOT / relative_dir # Add the relative directory from IN_ROOT to the OUT_ROOT so that the two are mirrored in terms of folder structure

    # Make the directory (regardless of whether it already exists or not) as well as all missing parent folders
    output_dir.mkdir(parents=True, exist_ok=True)

    # Create the texconv command
    cmd = [
        str(TEXCONV_PATH),
        "-ft", "png",
        "-y",
        "-o", str(output_dir),
        str(dds_path),
    ]

    # Run Command:
    subprocess.run(cmd, check=True)

    # Check if image was created
    expected_png = output_dir / (dds_path.stem + ".png")
    if not expected_png.exists():
        raise SystemExit(f"Conversion failed for {dds_path}, expected output file not found: {expected_png}")

def main():
    # Check if paths exist
    if not IN_ROOT.exists(): raise SystemExit(f"IN_ROOT DOES NOT EXIST: {IN_ROOT}")
    if not TEXCONV_PATH.exists(): raise SystemExit(f"TEXCONV_PATH DOES NOT EXIST: {TEXCONV_PATH}")

    # Create OUT_ROOT if it does not exist
    OUT_ROOT.mkdir(parents=True, exist_ok=True)

    # Find the dds files
    dds_files = list(IN_ROOT.rglob("*.dds"))
    num_of_dds_files = len(dds_files)
    print(f"Found {len(dds_files)} DDS files.")

    # Convert all dds files
    for i, dds in enumerate(dds_files, 1):
        print(f"[{i}/{num_of_dds_files}] Converting: {dds}")
        convert_dds_to_png(dds)

    # Print When Finished
    print("Process Finished")

if __name__ == "__main__":
    main()