### CLI 接口文档

**项目名称：** 图片水印命令行工具

**建议的命令格式：**

```bash
python watermark_cli.py <input_path> [OPTIONS]
```

*   `<input_path>`: 必选参数，可以是单个图片文件路径或包含图片文件的文件夹路径。

**参数表：**

| 参数名           | 短参数 | 类型     | 描述                                         | 默认值      |
| :--------------- | :----- | :------- | :------------------------------------------- | :---------- |
| `--font-size`    | `-s`   | `int`    | 水印文字的字体大小。                         | `30`        |
| `--color`        | `-c`   | `str`    | 水印文字的颜色，支持英文名（如 `red`）或十六进制（如 `#FF0000`）。 | `white`     |
| `--position`     | `-p`   | `str`    | 水印在图片上的位置。可选值：`top-left`, `top-center`, `top-right`, `middle-left`, `middle-center`, `middle-right`, `bottom-left`, `bottom-center`, `bottom-right`。 | `bottom-right` |
| `--output-suffix`| `-o`   | `str`    | 输出文件名的后缀，例如 `_watermarked` 会生成 `image_watermarked.jpg`。 | `_watermarked` |
| `--skip-no-exif` | `-e`   | `bool`   | 如果图片没有 EXIF 拍摄时间信息，是否跳过处理。 | `True`      |

**示例：**

1.  **处理单个图片，使用默认设置：**
    ```bash
    python watermark_cli.py /path/to/your/image.jpg
    ```

2.  **处理文件夹中的所有图片，自定义字体大小和颜色：**
    ```bash
    python watermark_cli.py /path/to/your/photos --font-size 50 --color '#0000FF'
    ```

3.  **处理文件夹中的所有图片，水印位置在左上角：**
    ```bash
    python watermark_cli.py /path/to/your/photos -p top-left
    ```

4.  **处理图片，不跳过无 EXIF 信息的图片（此时可能需要未来扩展功能来指定默认水印文本）：**
    ```bash
    python watermark_cli.py /path/to/your/photos --skip-no-exif False
    ```