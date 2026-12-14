# LUT Replica Lab

用成对照片拟合相机的色彩和影调，然后把结果导出成 3D LUT。每套 LUT 都放在 `luts/` 下的独立目录里，并在这里标明它适合什么底图。批量脚本也可以用来套自己的 LUT。

## 更新日志

### 2026-12-13 · 日光版 HNCS（LUT01）基本定稿

这次主要调整了人像肤色。新版尽量保留原片里自然的肤色和脸颊的红润，减轻了部分日光人像偏黄绿的问题。天空从深蓝到亮蓝的平滑过渡也保留了下来。日光人像和风景都可以用这一版。

Adobe Camera Raw 用的 [HNCS_ACR_64.cube](luts/nikon-z30-z50-zfc-hasselblad/HNCS_ACR_64.cube) 已从新版日光 LUT 重新采样。处理 NEF 时，建议先选 **Camera Standard（相机标准）**。

### 2026-12-09 · 日光版 HNCS（LUT01）

- 修正了天空从深蓝到亮蓝时过渡生硬、亮蓝偏青的问题。蓝色更纯净，渐变更自然。
- 改善了肤色和脸部明暗层次的还原。日光人像和风景可以使用同一套 LUT。
- 修正了旧版过于压暗的影调。按场景正常曝光即可，套用 LUT 无需再固定增加 +0.7 EV。建议使用**亮部重点测光（高光保护）**，尤其是画面里有白云、浅色衣物或水面反光时。
- 二号 LUT 是暖黄光暗光版，目前仍有色彩过渡问题，**暂不建议使用**。

## LUT 列表

| LUT | 机内使用 | 电脑端 | 适合的底图 | 输入和输出色彩空间 |
| --- | --- | --- | --- | --- |
| z30/z50/zfc to HNCS | [LUT01.YF4](luts/nikon-z30-z50-zfc-hasselblad/LUT01.YF4)，用于装有 WonderLantern 的 Nikon Z30 | [forPCuse.cube](luts/nikon-z30-z50-zfc-hasselblad/forPCuse.cube)（Python 批处理）<br>[HNCS_ACR_64.cube](luts/nikon-z30-z50-zfc-hasselblad/HNCS_ACR_64.cube)（Adobe Camera Raw） | Nikon Z30、Z50、Z fc 以标准风格拍摄的日光人像与风景 | sRGB Gamma → sRGB Gamma |
| z30/z50/zfc to HNCS 暗光版 | [LUT02.YF4](luts/nikon-z30-z50-zfc-hasselblad-yelowLow-light/LUT02.YF4)，用于装有 WonderLantern 的 Nikon Z30 | [forPCuse.cube](luts/nikon-z30-z50-zfc-hasselblad-yelowLow-light/forPCuse.cube)，供 `apply_lut.py` 读取 | Nikon Z30、Z50、Z fc 的暖黄光暗光场景，**暂不建议使用** | sRGB Gamma → sRGB Gamma |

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

### 机内和电脑怎么用

- **机内用 `LUT01.YF4`**。将文件放进启用了 WonderLantern 照片 LUT 功能的 Nikon Z30 存储卡 `Z30/LUT/` 目录，覆盖旧的同名文件。重新开机后，在扩展菜单的「照片 → 照片 LUT」中选择 **01**。
- **电脑用 `forPCuse.cube`**。它是 65³ 的 sRGB Gamma LUT，也是仓库批处理脚本默认使用的版本。拍摄后已经在机内套过 LUT 的 JPEG 可以直接使用，电脑批处理请选相同设置下未经套色的底图。

### 在 Adobe Camera Raw 中使用

下载 [HNCS_ACR_64.cube](luts/nikon-z30-z50-zfc-hasselblad/HNCS_ACR_64.cube)。它是从日光版重新采样的 **64 × 64 × 64（64³）** LUT，输入和输出都是 sRGB Gamma，适用于 Adobe Camera Raw 19.0 及更新版本的「应用 LUT」功能。[Adobe Camera Raw LUT 导入说明](https://helpx.adobe.com/cn/camera-raw/desktop/edit-and-enhance-images/tone-and-color/apply-luts-to-photos-in-camera-raw.html)

1. **NEF 建议先选 Camera Standard（相机标准）配置文件。** 在「配置文件 → 浏览 → 相机匹配（Camera Matching）」中选择 Camera Standard。日光 HNCS 是按尼康标准风格底图拟合的，使用这个配置文件能让 RAW 的底色更接近拟合时的底图。JPEG 或 TIFF 则建议使用尼康标准风格输出的 sRGB 文件。[Adobe Camera Raw 配置文件说明](https://helpx.adobe.com/cn/camera-raw/desktop/edit-and-enhance-images/tone-and-color/adjust-color-rendering-camera-camera.html)
2. 在「编辑 → 颜色分级 → 应用 LUT」里打开下拉菜单，选「选择文件」，导入 `HNCS_ACR_64.cube`，再从列表中选中 HNCS。

### 套用后有什么变化

1. **影调更接近正常曝光的底图。** 旧版偏暗的影调已修正，按场景测光即可。拍摄时无需为了套用 LUT 预先补偿 +0.7 EV。
2. **天空蓝色更纯净。** 从深蓝到亮蓝的过渡更平滑，亮天空的青色更少。
3. **尽量保留原片的自然肤色。** 日光人像的黄绿色偏有所减轻，脸颊的红润和明暗层次更自然。实际肤色仍会随光线和白平衡变化。

### 拍摄时的测光和白平衡

原图我就已经挺满意了。曝光、白平衡、光影和构图先到位，LUT 才适合拿来微调。我喜欢的哈苏照片观感，也有很大一部分来自准确的白平衡和恰到好处的暗角。

1. **推荐「亮部重点测光」（高光保护）。** 在 Nikon Z30 的照片 `i` 菜单中进入「测光」，选择「亮部重点测光」。拍白云、水面反光和浅色衣物时，这个模式会优先保留亮部细节。背光人像则一起确认脸部曝光。[尼康 Z30 测光说明](https://onlinemanual.nikonimglib.com/z30/zh-cn/07-02.html)
2. **室外白平衡先试「阴天」。** 我的 Nikon 在一些晴天场景里，用「晴天」看起来偏绿。那次用灰卡校准时，得到的晴天参考值大约是 **5755 K、色相 −0.33**，往品红挪一点点。这个数值是当时的校准读数。想存到机内，最好在当前光线下对着灰卡测一次，再保存到 **PRE** 的一个档位。[尼康白平衡与 PRE 说明](https://onlinemanual.nikonimglib.com/z30/zh-cn/07-02.html)
3. **大光比时试试动态 D-Lighting。** 天空、白云和背光地面同框时，可以从低或标准开始，看看阴影层次有没有改善，同时检查白云高光。它会改变 JPEG 的底图影调，比较 LUT 前后时请用同一张底图。[尼康静态照片说明](https://onlinemanual.nikonimglib.com/z30/zh-cn/07-02.html)
4. **用 WonderLantern 取景时，先关 LUT 预览测光和定白平衡。** @cacl2 的 WonderLantern 用硬件拟合实时预览效果。我的用法是先关掉预览，确认曝光和白平衡后再打开，看风格是否合适。[WonderLantern Z30 v0.7.0 发布说明](https://github.com/WonderLantern/wonder-lantern-z30/releases/tag/v0.7.0)

## z30/z50/zfc to HNCS 暗光版

二号 LUT 用暖黄色光源下的暗光样片拟合，例如黄灯下的室内或夜间街景。当前版本有色彩过渡问题，**暂不建议使用**。仓库保留这些文件供复现和测试，使用时仍以标准优化校准的 sRGB Gamma 图像作为底图。

- **机内用 `.YF4`**。把暗光版 `LUT02.YF4` 放进 Z30 存储卡的 `Z30/LUT/`，重启后在 Photo LUT 里选 **02**，机内名称为 `HNCS Low Light`。
- **电脑用 `.cube`**。用 `--lut` 指定暗光版的文件。

```bash
python apply_lut.py "/你的照片文件夹/Nikon 原图" \
  --lut "luts/nikon-z30-z50-zfc-hasselblad-yelowLow-light/forPCuse.cube"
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
