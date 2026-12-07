"""批量应用 sRGB Gamma 3D LUT，并输出全尺寸 sRGB 图片。"""

import argparse
from io import BytesIO
from pathlib import Path
import sys

import numpy as np
from PIL import Image, ImageCms, ImageOps
from scipy.interpolate import RegularGridInterpolator


DEFAULT_LUT = Path(__file__).resolve().parent / "luts" / "nikon-z30-z50-zfc-hasselblad" / "forPCuse.cube"
FORMATS = {".jpg": "JPEG", ".jpeg": "JPEG", ".png": "PNG"}
UNIT_DOMAIN = {
    "DOMAIN_MIN": [0.0, 0.0, 0.0],
    "DOMAIN_MAX": [1.0, 1.0, 1.0],
    "LUT_3D_INPUT_RANGE": [0.0, 1.0],
}


def load_cube(path):
    """读取纯 3D Cube。Cube 文件的红轴变化最快。"""
    size = None
    samples = []
    with path.open(encoding="utf-8-sig") as stream:
        for line_number, line in enumerate(stream, 1):
            fields = line.split("#", 1)[0].split()
            if not fields:
                continue
            name, *values = fields
            try:
                if name == "TITLE":
                    continue
                if name == "LUT_3D_SIZE":
                    if len(values) != 1 or size is not None:
                        raise ValueError("LUT_3D_SIZE 必须指定一次")
                    size = int(values[0])
                elif name in UNIT_DOMAIN:
                    if [float(value) for value in values] != UNIT_DOMAIN[name]:
                        raise ValueError("LUT 的输入范围必须是 [0, 1]")
                elif name.startswith("LUT_1D_"):
                    raise ValueError("请使用独立的 3D Cube")
                elif len(fields) == 3:
                    samples.append([float(value) for value in fields])
                else:
                    raise ValueError("每一行 LUT 数据必须包含三个数")
            except ValueError as exc:
                raise ValueError(f"{path.name} 第 {line_number} 行：{exc}") from exc

    if size is None or size < 2 or len(samples) != size ** 3:
        raise ValueError(f"{path.name} 的 LUT_3D_SIZE 与实际数据行数不一致")
    table = np.asarray(samples, dtype=np.float64).reshape(size, size, size, 3)
    if not np.isfinite(table).all():
        raise ValueError(f"{path.name} 的 LUT 包含非有限数值")
    axis = np.linspace(0.0, 1.0, size)
    return RegularGridInterpolator((axis, axis, axis), table.transpose(2, 1, 0, 3))


def convert_to_srgb(image, target_profile):
    """使用输入 ICC 配置转换至 sRGB，未标记的 RGB 和灰阶按 sRGB 处理。"""
    profile_bytes = image.info.get("icc_profile")
    if not profile_bytes:
        if image.mode == "CMYK":
            raise ValueError("CMYK 图像需要内嵌 ICC 配置")
        return image.convert("RGB")

    source_profile = ImageCms.ImageCmsProfile(BytesIO(profile_bytes))
    if image.mode == "CMYK":
        source = image
    elif image.mode in ("1", "L", "LA") and source_profile.profile.xcolor_space.strip() == "GRAY":
        source = image.convert("L")
    else:
        source = image.convert("RGB")
    return ImageCms.profileToProfile(source, source_profile, target_profile, outputMode="RGB")


def apply_image(source, destination, interpolate, srgb):
    """保留像素尺寸、Alpha 和可用的 EXIF，并为输出嵌入 sRGB ICC。"""
    file_format = FORMATS[source.suffix.lower()]
    with source.open("rb") as stream, Image.open(stream) as original:
        if original.format != file_format:
            raise ValueError("文件内容和扩展名不匹配")
        if getattr(original, "n_frames", 1) != 1:
            raise ValueError("暂不支持多帧图片")
        if file_format == "PNG":
            stream.seek(24)  # PNG IHDR 中的位深字段
            if stream.read(1) == b"\x10":
                raise ValueError("暂不支持 16 位 PNG，请先导出为 8 位 sRGB")
        image = ImageOps.exif_transpose(original)
        if "A" in image.getbands() or "transparency" in image.info:
            alpha = image.convert("RGBA").getchannel("A")
        else:
            alpha = None
        pixels = np.asarray(convert_to_srgb(image, srgb))
        metadata = {"icc_profile": srgb.tobytes()}
        if "dpi" in image.info:
            metadata["dpi"] = image.info["dpi"]
        exif = image.getexif()
        if exif:
            if 40961 in exif:
                exif[40961] = 1
            if 34665 in exif:
                photo_tags = exif.get_ifd(34665)
                photo_tags[40961] = 1  # EXIF ColorSpace = sRGB
                if 40962 in photo_tags:
                    photo_tags[40962] = image.width
                if 40963 in photo_tags:
                    photo_tags[40963] = image.height
            metadata["exif"] = exif.tobytes()

    mapped = np.empty_like(pixels)
    for first in range(0, len(pixels), 256):
        rows = slice(first, first + 256)
        block = pixels[rows].reshape(-1, 3) / 255.0
        result = np.rint(np.clip(interpolate(block), 0.0, 1.0) * 255.0)
        mapped[rows] = result.reshape(mapped[rows].shape).astype(np.uint8)

    output = Image.fromarray(mapped)
    if alpha is not None:
        output.putalpha(alpha)
    if file_format == "JPEG":
        metadata.update(quality=98, subsampling=0)

    # 独占创建，避免覆盖之前的输出，以及同名的原始照片。
    stream = destination.open("xb")
    try:
        with stream:
            output.save(stream, format=file_format, **metadata)
    except BaseException:
        destination.unlink(missing_ok=True)
        raise


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input_dir", type=Path, help="包含 JPG、JPEG 或 PNG 的图片文件夹")
    parser.add_argument("--lut", type=Path, default=DEFAULT_LUT, help="sRGB Gamma 3D Cube 文件，默认使用 z30/z50/zfc to HNCS")
    parser.add_argument("--output-dir", type=Path, help="输出目录，默认是输入目录下的 lut_output")
    args = parser.parse_args()

    input_dir = args.input_dir.resolve()
    if not input_dir.is_dir():
        parser.error(f"输入目录不存在：{input_dir}")
    output_dir = (args.output_dir or input_dir / "lut_output").resolve()
    if output_dir == input_dir:
        parser.error("输出目录必须与输入目录不同")
    sources = sorted(path for path in input_dir.iterdir()
                     if path.is_file() and not path.name.startswith(".") and path.suffix.lower() in FORMATS)
    if not sources:
        parser.error(f"没有找到 JPG、JPEG 或 PNG：{input_dir}")
    try:
        interpolate = load_cube(args.lut)
        srgb = ImageCms.ImageCmsProfile(ImageCms.createProfile("sRGB"))
        output_dir.mkdir(parents=True, exist_ok=True)
    except (OSError, ValueError, ImageCms.PyCMSError) as exc:
        parser.error(str(exc))

    written = skipped = failed = 0
    for source in sources:
        destination = output_dir / source.name
        if destination.exists():
            print(f"跳过已有文件 {destination}")
            skipped += 1
            continue
        try:
            apply_image(source, destination, interpolate, srgb)
        except FileExistsError:
            print(f"跳过已有文件 {destination}")
            skipped += 1
        except (OSError, ValueError, TypeError, ImageCms.PyCMSError, Image.DecompressionBombError) as exc:
            print(f"处理失败 {source.name}：{exc}", file=sys.stderr)
            failed += 1
        else:
            print(f"已输出 {destination}")
            written += 1
    print(f"完成：输出 {written} 张，跳过 {skipped} 张，失败 {failed} 张")
    return int(failed > 0)


if __name__ == "__main__":
    raise SystemExit(main())
