# LUT Replica Lab

用成对照片拟合相机的色彩和影调，然后把结果导出成 3D LUT。每套 LUT 都放在 `luts/` 下的独立目录里，并在这里标明它适合什么底图。批量脚本也可以用来套自己的 LUT。

## LUT 列表

| LUT | 机内使用 | 电脑端 Python 批处理 | 适合的底图 | 输入和输出色彩空间 |
| --- | --- | --- | --- | --- |
| z30/z50/zfc to HNCS | [LUT01.YF4](luts/nikon-z30-z50-zfc-hasselblad/LUT01.YF4)，用于装有 WonderLantern 的 Nikon Z30 | [forPCuse.cube](luts/nikon-z30-z50-zfc-hasselblad/forPCuse.cube)，供 `apply_lut.py` 读取 | Nikon Z30、Z50、Z fc 的标准风格照片，推荐先在日光场景试用 | sRGB Gamma → sRGB Gamma |
| z30/z50/zfc to HNCS 暗光版 | [LUT02.YF4](luts/nikon-z30-z50-zfc-hasselblad-low-light/LUT02.YF4)，用于装有 WonderLantern 的 Nikon Z30 | [forPCuse.cube](luts/nikon-z30-z50-zfc-hasselblad-low-light/forPCuse.cube)，供 `apply_lut.py` 读取 | Nikon Z30、Z50、Z fc 的标准风格暗光照片，适合画面里有暖黄色光源的场景 | sRGB Gamma → sRGB Gamma |

## z30/z50/zfc to HNCS

这套 LUT 从日光下成对的 Nikon 和 Hasselblad 样片里学习色彩和影调，导出为 65³ 的 `.cube`，保留拟合得到的影调。三款 Nikon 用的是同一款 20.9 MP DX 传感器，所以我把这套 LUT 用于这三款机型。实际效果也取决于机内设置、白平衡和显影流程。[Nikon Z30 发布说明](https://www.nikon.com/company/news/2022/0629_mirrorless_01/) · [Imaging Resource 机型对照](https://www.imaging-resource.com/cameras/nikon-z-30-review/)

### 机内怎么设

| 设置 | 值 |
| --- | --- |
| 色彩空间 | sRGB |
| 优化校准（Picture Control） | 标准（Standard） |
| 锐化（Sharpening） | 0 |
| 清晰度（Clarity） | 0 |

拟合时用的是这样的标准风格底图。拍 JPEG 可以直接套用。如果拍 NEF，在 NX Studio 等软件中沿用机型的标准风格和上述设置，先导出到 sRGB，再套 LUT。其他软件导入时，输入和输出都选 sRGB，使用带 sRGB 编码的图像。[尼康优化校准说明](https://onlinemanual.nikonimglib.com/z30/zh-cn/09-03-11.html) · [尼康色彩空间说明](https://onlinemanual.nikonimglib.com/z30/en/09-03-13.html)

### 套用后有什么变化

其实我觉得对比下来差别没有很大。下面是我在这批照片中看到的变化。

1. **影调会暗一点。** 有些场景可以试着给底图增加约 **+0.7 EV**，看看亮部和暗部的层次。曝光本来就合适时，可以直接套用。
2. **绿色更浓一些，蓝色更干净。** 在我的样片里，有些 Nikon 原图的蓝带一点紫，套完会收一点紫味。
3. **整体调性略偏蓝。** 在阴影、天空和中性色上，可以留意这种变化是否适合当天的光线。

### 我更在意的三个前期设置

原图我就已经挺满意了。曝光、白平衡、光影和构图先到位，LUT 才适合拿来微调。我喜欢的哈苏照片观感，也有很大一部分来自准确的白平衡和恰到好处的暗角。

1. ☝️ **室外白平衡先试「阴天」。** 我的 Nikon 在一些晴天场景里，用「晴天」看起来偏绿。那次用灰卡校准时，得到的晴天参考值大约是 **5755 K、色相 −0.33**，往品红挪一点点。这个数值是当时的校准读数。想存到机内，最好在当前光线下对着灰卡测一次，再保存到 **PRE** 的一个档位。[尼康白平衡与 PRE 说明](https://onlinemanual.nikonimglib.com/z30/zh-cn/07-02.html)
2. ✌️ **大光比时试试动态 D-Lighting。** 天空、白云和背光地面同框时，可以从低或标准开始，看看阴影层次有没有改善，同时检查白云高光。它会改变 JPEG 的底图影调，比较 LUT 前后时请用同一张底图。[尼康静态照片说明](https://onlinemanual.nikonimglib.com/z30/zh-cn/07-02.html)
3. 👌 **用 WonderLantern 取景时，先关 LUT 预览测光和定白平衡。** @cacl2 的 WonderLantern 用硬件拟合实时预览效果。我的用法是先关掉预览，确认曝光和白平衡后再打开，看风格是否合适。[WonderLantern Z30 v0.7.0 发布说明](https://github.com/WonderLantern/wonder-lantern-z30/releases/tag/v0.7.0)

## z30/z50/zfc to HNCS 暗光版

这套 LUT 用暗光样片拟合，适合成片里带有暖黄色照明的场景，例如黄灯下的室内或夜间街景。按白平衡设定后画面里的光线颜色选用。底图沿用上面的标准优化校准设置，LUT 的输入和输出都是 sRGB Gamma。

- **机内用 `.YF4`**。把暗光版 `LUT02.YF4` 放进 Z30 存储卡的 `Z30/LUT/`，重启后在 Photo LUT 里选 **02**，机内名称为 `HNCS Low Light`。
- **电脑用 `.cube`**。用 `--lut` 指定暗光版的文件。

```bash
python apply_lut.py "/你的照片文件夹/Nikon 原图" \
  --lut "luts/nikon-z30-z50-zfc-hasselblad-low-light/forPCuse.cube"
```

## 批量套用到一整个文件夹

准备 Python 3.9 或更新版本。在仓库目录打开终端，安装依赖。

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Windows PowerShell 可以用 `py -m venv .venv` 创建环境，再运行 `.\.venv\Scripts\Activate.ps1` 激活。

把照片放在一个文件夹，对这个文件夹运行脚本。路径里有空格时，把整段路径加上引号。

```bash
python apply_lut.py "/你的照片文件夹/Nikon 原图"
```

电脑端脚本默认读取 **z30/z50/zfc to HNCS** 的 `forPCuse.cube`。处理当前文件夹这一层的 JPEG 和 8 位 PNG，输出到该文件夹里的 `lut_output/`，保持原图尺寸。脚本会按图片内嵌的 ICC 转成 sRGB 后应用 LUT，并给成片嵌入 sRGB ICC。没有 ICC 的 RGB 和灰阶图像按 sRGB 读入。已有的同名成片会跳过。要另出一版，可以指定不同的输出目录。

```bash
python apply_lut.py "/你的照片文件夹/Nikon 原图" \
  --lut "luts/你的LUT目录/你的LUT.cube" \
  --output-dir "/你的照片文件夹/另一套仿色"
```

以后新增 LUT，可以在 `luts/` 下开一个目录，把文件放进去，再往表里补上它的适用底图和色彩空间。通用脚本读取输入范围为 `[0, 1]` 的独立 3D `.cube`，并按 sRGB Gamma 解释其输入和输出，选其他 LUT 前先看它的色彩空间说明。

玩机愉快 🤳
