import argparse
import os
import sys
from typing import List

from image_processor import ImageProcessor
from utils import create_output_directory, generate_output_filepath, is_image_file, setup_logging

def main():
    parser = argparse.ArgumentParser(description="为图片添加基于 EXIF 拍摄时间的水印。")
    parser.add_argument("input_path", type=str,
                        help="单个图片文件路径或包含图片文件的文件夹路径。")
    parser.add_argument("--font-size", "-s", type=int, default=30,
                        help="水印文字的字体大小。")
    parser.add_argument("--color", "-c", type=str, default="white",
                        help="水印文字的颜色，支持英文名（如 `red`）或十六进制（如 `#FF0000`）。")
    parser.add_argument("--position", "-p", type=str, default="bottom-right",
                        choices=["top-left", "top-center", "top-right",
                                 "middle-left", "middle-center", "middle-right",
                                 "bottom-left", "bottom-center", "bottom-right"],
                        help="水印在图片上的位置。")
    parser.add_argument("--output-suffix", "-o", type=str, default="_watermarked",
                        help="输出文件名的后缀，例如 `_watermarked` 会生成 `image_watermarked.jpg`。")
    parser.add_argument("--skip-no-exif", "-e", type=bool, default=True,
                        help="如果图片没有 EXIF 拍摄时间信息，是否跳过处理。")

    args = parser.parse_args()

    # Setup logging
    logger = setup_logging()

    image_paths: List[str] = []
    if os.path.isfile(args.input_path):
        if is_image_file(args.input_path):
            image_paths.append(args.input_path)
        else:
            logger.error(f"输入路径 '{args.input_path}' 是一个文件，但不是支持的图片格式。")
            sys.exit(1)
    elif os.path.isdir(args.input_path):
        for root, _, files in os.walk(args.input_path):
            for file in files:
                full_path = os.path.join(root, file)
                if is_image_file(full_path):
                    image_paths.append(full_path)
    else:
        logger.error(f"输入路径 '{args.input_path}' 不存在或不是有效的文件/文件夹。")
        sys.exit(1)

    if not image_paths:
        logger.warning("未找到任何支持的图片文件进行处理。")
        sys.exit(0)

    processor = ImageProcessor(
        font_size=args.font_size,
        color=args.color,
        position=args.position
    )

    processed_count = 0
    skipped_count = 0

    for img_path in image_paths:
        logger.info(f"正在处理图片: {img_path}")
        try:
            watermark_text = processor.get_exif_date(img_path)
            if not watermark_text:
                if args.skip_no_exif:
                    logger.warning(f"图片 '{img_path}' 没有 EXIF 拍摄时间信息，已跳过。")
                    skipped_count += 1
                    continue
                else:
                    logger.warning(f"图片 '{img_path}' 没有 EXIF 拍摄时间信息，但 --skip-no-exif 为 False。当前版本不支持为无 EXIF 图片添加默认水印，已跳过。")
                    skipped_count += 1
                    continue

            output_dir = create_output_directory(img_path)
            output_filepath = generate_output_filepath(img_path, output_dir, args.output_suffix)

            processor.add_watermark(img_path, watermark_text, output_filepath)
            logger.info(f"成功为图片 '{img_path}' 添加水印，保存至 '{output_filepath}'。")
            processed_count += 1

        except Exception as e:
            logger.error(f"处理图片 '{img_path}' 时发生错误: {e}")
            skipped_count += 1

    logger.info(f"处理完成。成功添加水印图片: {processed_count} 张，跳过图片: {skipped_count} 张。")

if __name__ == "__main__":
    main()