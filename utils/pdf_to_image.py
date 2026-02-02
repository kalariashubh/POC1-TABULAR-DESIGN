from pdf2image import convert_from_path
from PIL import Image
import os

MAX_WIDTH = 2000

def resize_image(img: Image.Image) -> Image.Image:
    if img.width > MAX_WIDTH:
        ratio = MAX_WIDTH / img.width
        new_height = int(img.height * ratio)
        img = img.resize((MAX_WIDTH, new_height), Image.LANCZOS)
    return img

def pdf_to_images(pdf_path, output_dir="images"):
    os.makedirs(output_dir, exist_ok=True)

    base_name = os.path.splitext(os.path.basename(pdf_path))[0]

    pages = convert_from_path(pdf_path, dpi=150)

    image_paths = []
    for i, page in enumerate(pages):
        page = resize_image(page)

        if len(pages) == 1:
            img_name = f"{base_name}.png"
        else:
            img_name = f"{base_name}_page_{i+1}.png"

        img_path = os.path.join(output_dir, img_name)
        page.save(img_path, "PNG", optimize=True)
        image_paths.append(img_path)

    return image_paths
