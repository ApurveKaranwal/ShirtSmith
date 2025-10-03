import sys
import os
from PIL import Image, ImageOps

def main():
    if len(sys.argv) != 3:
        sys.exit("Usage: python shirt.py input.jpg output.jpg")

    infile, outfile = sys.argv[1], sys.argv[2]


    valid_exts = (".jpg", ".jpeg", ".png")
    in_ext = os.path.splitext(infile)[1].lower()
    out_ext = os.path.splitext(outfile)[1].lower()

    if in_ext not in valid_exts or out_ext not in valid_exts:
        sys.exit("Input and output must end with .jpg, .jpeg, or .png")


    if in_ext != out_ext:
        sys.exit("Input and output must have the same file extension")


    if not os.path.exists(infile):
        sys.exit("Input file does not exist")


    script_dir = os.path.dirname(os.path.abspath(__file__))  #__file__ is shirt.py
    shirt_path = os.path.join(script_dir, "shirt.png")  #checking if shirt.png and shirt.py are in same dir.

    if not os.path.exists(shirt_path):
        sys.exit("shirt.png not found in script directory")     #both not in same directory


    try:
        shirt = Image.open(shirt_path)
    except Exception:
        sys.exit("Could not open shirt.png")

    try:
        photo = Image.open(infile)
    except Exception:
        sys.exit("Could not open input image")

    # Resize/crop the input photo to exactly the shirt size
    photo = ImageOps.fit(photo, shirt.size)

    # Paste shirt on top, using shirt's alpha channel as mask
    photo.paste(shirt, (0, 0), shirt)

    # Save the result
    try:
        photo.save(outfile)
    except Exception:
        sys.exit("Could not save output image")

if __name__ == "__main__":
    main()
