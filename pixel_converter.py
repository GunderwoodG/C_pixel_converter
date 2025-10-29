from PIL import Image

# === CONFIGURATION ===
INPUT_IMAGE = "hokie_e.png"     # Replace with your image file
OUTPUT_FILE = "image_data.c"       # Output C file
MAX_COLORS = 256                   # 8-bit palette

# === LOAD AND CONVERT IMAGE ===
img = Image.open(INPUT_IMAGE).convert("P", palette=Image.ADAPTIVE, colors=MAX_COLORS)
width, height = img.size
pixels = list(img.getdata())
palette = img.getpalette()[:MAX_COLORS * 3]  # RGB triplets

# === CONVERT PALETTE TO 0xRRGGBB ===
def rgb_to_hex(r, g, b):
    return (r << 16) | (g << 8) | b

palette_hex = [rgb_to_hex(palette[i], palette[i+1], palette[i+2]) for i in range(0, len(palette), 3)]

# === WRITE TO C FILE ===
with open(OUTPUT_FILE, "w") as f:
    f.write(f"// Image size: {width}x{height}, 8BPP indexed\n\n")

    # Palette
    f.write("const unsigned long palette[] = {\n")
    for i, color in enumerate(palette_hex):
        f.write(f"    0x{color:06x},")
        if (i + 1) % 8 == 0:
            f.write("\n")
    f.write("\n};\n\n")

    # Pixel data
    f.write("const unsigned char pixel_data[] = {\n")
    for i, p in enumerate(pixels):
        f.write(f"    0x{p:02x},")
        if (i + 1) % 16 == 0:
            f.write("\n")
    f.write("\n};\n\n")

    # Optional tImage struct
    f.write("const tImage image = {\n")
    f.write("    IMAGE_FMT_8BPP_UNCOMP,\n")
    f.write(f"    {width},\n")
    f.write(f"    {height},\n")
    f.write(f"    {MAX_COLORS},\n")
    f.write("    palette,\n")
    f.write("    pixel_data\n")
    f.write("};\n")