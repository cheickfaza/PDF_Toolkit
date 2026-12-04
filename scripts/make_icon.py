"""Generate the PDF Toolkit application icon (.png and .ico).

Cross-platform: works on Linux (CI, dev), Windows and macOS.
The generated files are written to gui/assets/.
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ASSETS = Path(__file__).resolve().parent.parent / "gui" / "assets"
SIZE = 512
ACCENT = (229, 72, 77)
ACCENT_DARK = (197, 58, 65)

FONT_CANDIDATES = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
    "C:/Windows/Fonts/arialbd.ttf",
    "C:/Windows/Fonts/segoeuib.ttf",
    "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
    "/System/Library/Fonts/Helvetica.ttc",
]


def load_font(size: int):
    for candidate in FONT_CANDIDATES:
        if Path(candidate).exists():
            try:
                return ImageFont.truetype(candidate, size)
            except Exception:
                continue
    return ImageFont.load_default()


def build():
    ASSETS.mkdir(parents=True, exist_ok=True)
    img = Image.new("RGBA", (SIZE, SIZE), (0, 0, 0, 0))

    # Vertical gradient background
    grad = Image.new("RGBA", (SIZE, SIZE))
    for y in range(SIZE):
        ratio = y / (SIZE - 1)
        color = tuple(
            int(ACCENT[i] + (ACCENT_DARK[i] - ACCENT[i]) * ratio)
            for i in range(3)
        ) + (255,)
        for x in range(SIZE):
            grad.putpixel((x, y), color)

    mask = Image.new("L", (SIZE, SIZE), 0)
    ImageDraw.Draw(mask).rounded_rectangle(
        [8, 8, SIZE - 8, SIZE - 8], radius=104, fill=255
    )
    img.paste(grad, (0, 0), mask)

    draw = ImageDraw.Draw(img)

    # White document with folded corner
    doc_points = [(150, 104), (296, 104), (360, 168), (360, 408), (150, 408)]
    draw.rounded_rectangle([150, 104, 360, 408], radius=14,
                           fill=(255, 255, 255, 255))
    draw.polygon(doc_points, fill=(255, 255, 255, 255))
    draw.polygon([(296, 104), (296, 168), (360, 168)],
                 fill=(203, 208, 218, 255))

    # "PDF" text in accent red
    font = load_font(92)
    bbox = draw.textbbox((0, 0), "PDF", font=font)
    w = bbox[2] - bbox[0]
    h = bbox[3] - bbox[1]
    draw.text(((SIZE - w) / 2 - bbox[0], 268 - bbox[1]), "PDF",
              font=font, fill=(229, 72, 77, 255))

    png_path = ASSETS / "icon.png"
    ico_path = ASSETS / "icon.ico"
    img.save(png_path)
    img.save(ico_path, sizes=[(16, 16), (24, 24), (32, 32), (48, 48),
                              (64, 64), (128, 128), (256, 256)])
    print(f"icon written: {png_path}")
    print(f"icon written: {ico_path}")


if __name__ == "__main__":
    build()
