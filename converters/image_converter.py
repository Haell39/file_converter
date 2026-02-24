from PIL import Image


def convert_image(input_path: str, output_path: str, target_format: str) -> None:
    fmt = target_format.upper()
    if fmt == "JPG":
        fmt = "JPEG"

    img = Image.open(input_path)

    # Flatten transparency for formats that don't support alpha
    if fmt in ("JPEG", "BMP") and img.mode in ("RGBA", "LA", "P"):
        # Convert palette images to RGBA first
        if img.mode == "P":
            img = img.convert("RGBA")
        background = Image.new("RGB", img.size, (255, 255, 255))
        if img.mode in ("RGBA", "LA"):
            background.paste(img, mask=img.split()[-1])
        else:
            background.paste(img)
        img = background
    elif img.mode == "P" and fmt != "GIF":
        img = img.convert("RGBA")

    save_kwargs = {}
    if fmt == "JPEG":
        save_kwargs["quality"] = 92
        save_kwargs["subsampling"] = 0

    img.save(output_path, fmt, **save_kwargs)
