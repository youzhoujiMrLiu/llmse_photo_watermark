from PIL import Image, ImageDraw, ImageFont, ExifTags
import os
from typing import Optional

from utils import get_rgb_color, setup_logging

class ImageProcessor:
    def __init__(self, font_size: int, color: str, position: str):
        self.logger = setup_logging()
        self.font_size = font_size
        self.color = color
        self.position = position
        self.font = self._load_font()

    def _load_font(self):
        # 尝试加载系统默认字体，或者指定一个通用字体
        try:
            # 优先使用 Arial，如果系统没有则尝试其他通用字体
            return ImageFont.truetype("arial.ttf", self.font_size)
        except IOError:
            self.logger.warning("未找到 Arial 字体，尝试使用默认字体。")
            return ImageFont.load_default()

    def get_exif_date(self, image_path: str) -> Optional[str]:
        try:
            with Image.open(image_path) as img:
                exif_data = img._getexif()
                if exif_data:
                    for tag, value in exif_data.items():
                        decoded = ExifTags.TAGS.get(tag, tag)
                        if decoded == "DateTimeOriginal" or decoded == "DateTimeDigitized":
                            # EXIF 日期格式通常为 "YYYY:MM:DD HH:MM:SS"
                            date_part = value.split(" ")[0]
                            return date_part.replace(":", "-")
            return None
        except Exception as e:
            self.logger.error(f"提取图片 '{image_path}' 的 EXIF 信息失败: {e}")
            return None

    def _calculate_watermark_position(self, image_width: int, image_height: int, text_width: int, text_height: int):
        padding = 10 # 边距

        if self.position == "top-left":
            return padding, padding
        elif self.position == "top-center":
            return (image_width - text_width) // 2, padding
        elif self.position == "top-right":
            return image_width - text_width - padding, padding
        elif self.position == "middle-left":
            return padding, (image_height - text_height) // 2
        elif self.position == "middle-center":
            return (image_width - text_width) // 2, (image_height - text_height) // 2
        elif self.position == "middle-right":
            return image_width - text_width - padding, (image_height - text_height) // 2
        elif self.position == "bottom-left":
            return padding, image_height - text_height - padding
        elif self.position == "bottom-center":
            return (image_width - text_width) // 2, image_height - text_height - padding
        elif self.position == "bottom-right":
            return image_width - text_width - padding, image_height - text_height - padding
        else:
            return image_width - text_width - padding, image_height - text_height - padding # 默认右下角

    def add_watermark(self, image_path: str, watermark_text: str, output_path: str):
        try:
            with Image.open(image_path).convert("RGBA") as img:
                draw = ImageDraw.Draw(img)
                text_color = get_rgb_color(self.color)

                # ✅ 使用 textbbox 替代已废弃的 textsize
                bbox = draw.textbbox((0, 0), watermark_text, font=self.font)
                text_width = bbox[2] - bbox[0]
                text_height = bbox[3] - bbox[1]

                # 计算水印位置
                x, y = self._calculate_watermark_position(img.width, img.height, text_width, text_height)

                # 在指定位置绘制文字
                draw.text((x, y), watermark_text, font=self.font, fill=text_color)

                # 转换回 RGB 以保存为 JPG
                if img.mode == 'RGBA':
                    img = img.convert('RGB')

                img.save(output_path)
        except Exception as e:
            self.logger.error(f"为图片 '{image_path}' 添加水印失败: {e}")
            raise