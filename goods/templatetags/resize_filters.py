from django import template
from django.core.files.storage import default_storage
from PIL import Image
from io import BytesIO
from django.core.files.base import ContentFile
import os

register = template.Library()

@register.filter
def enlarge_image(image_field, scale=2):
    if not image_field:
        return ""

    path = image_field.path
    name, ext = os.path.splitext(image_field.name)
    enlarged_name = f"{name}_x{scale}{ext}"
    enlarged_path = os.path.join("media", enlarged_name)


    if default_storage.exists(enlarged_name):
        return default_storage.url(enlarged_name)


    with Image.open(path) as img:
        new_size = (img.width * scale, img.height * scale)
        enlarged_img = img.resize(new_size, Image.LANCZOS)

        buffer = BytesIO()
        enlarged_img.save(buffer, format='JPEG', quality=95)
        default_storage.save(enlarged_name, ContentFile(buffer.getvalue()))

    return default_storage.url(enlarged_name)