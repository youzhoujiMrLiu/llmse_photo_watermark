import os
import logging
from typing import Tuple

def setup_logging():
    logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
    return logging.getLogger(__name__)

def is_image_file(filepath: str) -> bool:
    image_extensions = (".jpg", ".jpeg", ".png", ".gif", ".bmp", ".tiff", ".webp")
    return filepath.lower().endswith(image_extensions)

def create_output_directory(original_image_path: str) -> str:
    base_dir = os.path.dirname(original_image_path)
    dir_name = os.path.basename(base_dir)
    output_dir = os.path.join(base_dir, f"{dir_name}_watermark")
    os.makedirs(output_dir, exist_ok=True)
    return output_dir

def generate_output_filepath(original_image_path: str, output_dir: str, suffix: str) -> str:
    base_name = os.path.basename(original_image_path)
    name, ext = os.path.splitext(base_name)
    new_name = f"{name}{suffix}{ext}"
    output_filepath = os.path.join(output_dir, new_name)

    counter = 1
    while os.path.exists(output_filepath):
        new_name = f"{name}{suffix}_{counter}{ext}"
        output_filepath = os.path.join(output_dir, new_name)
        counter += 1
    return output_filepath

def get_rgb_color(color_name_or_hex: str) -> Tuple[int, int, int]:
    color_map = {
        "red": (255, 0, 0),
        "green": (0, 255, 0),
        "blue": (0, 0, 255),
        "white": (255, 255, 255),
        "black": (0, 0, 0),
        "yellow": (255, 255, 0),
        "cyan": (0, 255, 255),
        "magenta": (255, 0, 255),
    }

    color_name_or_hex = color_name_or_hex.lower()

    if color_name_or_hex in color_map:
        return color_map[color_name_or_hex]
    elif color_name_or_hex.startswith("#") and len(color_name_or_hex) == 7:
        try:
            hex_color = color_name_or_hex[1:]
            return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))
        except ValueError:
            setup_logging().warning(f"无效的十六进制颜色码: {color_name_or_hex}，使用默认白色。")
            return color_map["white"]
    else:
        setup_logging().warning(f"不支持的颜色名称或格式: {color_name_or_hex}，使用默认白色。")
        return color_map["white"]