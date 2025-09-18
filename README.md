# 图片水印命令行工具

一个简单易用的命令行工具，用于为图片添加基于 EXIF 拍摄时间的水印。

## 功能特性

*   从图片 EXIF 信息中提取拍摄日期作为水印。
*   支持自定义水印字体大小、颜色和位置。
*   支持处理单个图片文件或整个图片文件夹。
*   自动将处理后的图片保存到独立的输出目录。

## 安装

1.  **克隆仓库 (如果适用):**
    ```bash
    git clone https://github.com/your_username/photo_watermark.git
    cd photo_watermark
    ```

2.  **创建并激活虚拟环境 (推荐):**
    ```bash
    python -m venv venv
    # Windows
    .\venv\Scripts\activate
    # macOS/Linux
    source venv/bin/activate
    ```

3.  **安装依赖：**
    ```bash
    pip install Pillow
    ```

## 使用示例

### 基本用法

处理单个图片文件，使用默认设置 (字体大小 30, 颜色白色, 右下角):

```bash
python watermark_cli.py /path/to/your/image.jpg
```

处理一个文件夹中的所有图片，使用默认设置:

```bash
python watermark_cli.py /path/to/your/photos_folder
```

### 自定义水印样式

设置字体大小为 50，颜色为蓝色 (十六进制):

```bash
python watermark_cli.py /path/to/your/image.jpg --font-size 50 --color '#0000FF'
```

设置水印位置为左上角:

```bash
python watermark_cli.py /path/to/your/image.jpg --position top-left
```

### 其他选项

设置输出文件后缀为 `_dated`:

```bash
python watermark_cli.py /path/to/your/image.jpg --output-suffix _dated
```

跳过没有 EXIF 拍摄时间信息的图片 (默认行为):

```bash
python watermark_cli.py /path/to/your/photos_folder --skip-no-exif True
```

## 注意事项

*   **EXIF 信息：** 本工具依赖图片的 EXIF 拍摄时间信息。如果图片不包含此信息，默认情况下会被跳过。您可以通过 `--skip-no-exif False` 更改此行为，但目前版本不会为无 EXIF 图片添加水印。
*   **输出目录：** 处理后的图片将保存到原图片所在目录下的 `{原目录名}_watermark` 子目录中。
*   **字体：** 目前使用系统默认字体。未来版本可能支持自定义字体。
*   **颜色：** 支持标准颜色名称 (如 `red`, `blue`) 和十六进制颜色码 (如 `#FF0000`)。