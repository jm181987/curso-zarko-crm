"""Generate a social preview from the original ZARKO logo."""
from PIL import Image

with Image.open("logo.webp") as source:
    logo = source.convert("RGBA")
    logo = logo.crop(logo.getbbox())
    logo.thumbnail((520, 400), Image.Resampling.LANCZOS)
    # Enlarge the supplied small logo proportionally for the preview.
    scale = min(520 / logo.width, 400 / logo.height)
    if scale > 1:
        logo = logo.resize((round(logo.width * scale), round(logo.height * scale)), Image.Resampling.LANCZOS)
    preview = Image.new("RGB", (1200, 630), "#081631")
    preview.paste(logo, ((1200 - logo.width) // 2, (630 - logo.height) // 2), logo)
    preview.save("og-image.png", optimize=True)
