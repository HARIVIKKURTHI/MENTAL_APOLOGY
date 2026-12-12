
from PIL import Image, ImageOps, ImageEnhance, ImageFilter

# ==========================================
# MENTAL APOLOGY - PORTRAIT PREPARATION
# ==========================================

INPUT_FILE = "mental.jpg"
OUTPUT_FILE = "mental_portrait.jpg"

CANVAS_WIDTH = 600
CANVAS_HEIGHT = 675

try:
    # 1. Load and correct image orientation
    original = Image.open(INPUT_FILE)
    original = ImageOps.exif_transpose(original).convert("RGB")

    print("Original image:", original.size)

    # 2. Gently improve image quality
    original = ImageEnhance.Contrast(original).enhance(1.08)
    original = ImageEnhance.Color(original).enhance(1.05)
    original = ImageEnhance.Sharpness(original).enhance(1.15)

    # 3. Create a background using her own photograph
    background = ImageOps.fit(
        original,
        (CANVAS_WIDTH, CANVAS_HEIGHT),
        method=Image.Resampling.LANCZOS
    )

    background = background.filter(
        ImageFilter.GaussianBlur(radius=22)
    )

    # Slightly darken the background
    background = ImageEnhance.Brightness(background).enhance(0.55)

    # 4. Resize the original without stretching or cropping
    foreground = ImageOps.contain(
        original,
        (560, 635),
        method=Image.Resampling.LANCZOS
    )

    # 5. Place original photograph in the centre
    x = (CANVAS_WIDTH - foreground.width) // 2
    y = (CANVAS_HEIGHT - foreground.height) // 2

    background.paste(foreground, (x, y))

    # 6. Save high-quality particle source
    background.save(
        OUTPUT_FILE,
        "JPEG",
        quality=98,
        optimize=True
    )

    print("\nSUCCESS!")
    print("Portrait:", OUTPUT_FILE)
    print("Canvas:", background.size)
    print("Original proportions preserved.")
    print("Ready for nanobot animation!")

except FileNotFoundError:
    print("ERROR: mental.jpg not found!")
    print("Keep mental.jpg in the same folder as this script.")

except Exception as error:
    print("ERROR:", error)
