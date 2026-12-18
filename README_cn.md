# text_blind_watermark

文本隐水印，用来把一段信息嵌入到一段明文中，使信息隐密不可见，并且旁人无法察觉到嵌入后明文的变化。


[![PyPI](https://img.shields.io/pypi/v/text_blind_watermark)](https://pypi.org/project/text_blind_watermark/)
[![Build Status](https://app.travis-ci.com/guofei9987/text_blind_watermark.svg?branch=main)](https://app.travis-ci.com/guofei9987/text_blind_watermark)
[![codecov](https://codecov.io/gh/guofei9987/text_blind_watermark/branch/main/graph/badge.svg?token=85EAN4IVM6)](https://codecov.io/gh/guofei9987/text_blind_watermark)
[![License](https://img.shields.io/pypi/l/text_blind_watermark.svg)](https://github.com/guofei9987/text_blind_watermark/blob/master/LICENSE)
![Python](https://img.shields.io/badge/python->=3.5-green.svg)
![Platform](https://img.shields.io/badge/platform-windows%20|%20linux%20|%20macos-green.svg)
[![stars](https://img.shields.io/github/stars/guofei9987/text_blind_watermark.svg?style=social)](https://github.com/guofei9987/text_blind_watermark/)
[![fork](https://img.shields.io/github/forks/guofei9987/text_blind_watermark?style=social)](https://github.com/guofei9987/text_blind_watermark/fork)
[![Downloads](https://pepy.tech/badge/text_blind_watermark)](https://pepy.tech/project/text_blind_watermark)


- **在线试用**： [https://www.guofei.site/os/text_wm.html](https://www.guofei.site/os/text_wm.html)
- Video demo：[https://www.bilibili.com/video/BV1m3411s7kT](https://www.bilibili.com/video/BV1m3411s7kT)
- **Rust 版本:** [https://github.com/guofei9987/hidden_watermark](https://github.com/guofei9987/hidden_watermark)
- **中文 readme** [README_cn.md](README_cn.md)
- **源码:** [https://github.com/guofei9987/text_blind_watermark](https://github.com/guofei9987/text_blind_watermark)



经测试，在这些场景下信息隐藏比较完美
- [x] MacBook 版本的 Chrome 浏览器，包括知乎网页版、微博网页版等。
- [x] Mac/Windows 系统自带的文本编辑器
- [x] 微信、钉钉。Mac/Iphone 版均可
- [x] 苹果备忘录
- [x] 用 Chrome 打开 github.com 上的代码文件和文本文件（但md文件不行）
- [x] 用复制/黏贴 (ctrl+c/v) 的方式在上述平台之间黏贴
- [x] 欢迎补充

以下平台测试通过：
- Chrome（Mac，包括知乎、微博等的网页版）
- 系统文本编辑器（Mac/Windows）
- 微信、钉钉（Mac/iPhone）
- 苹果备忘录
- GitHub 上的文本/代码文件（.md 文件除外）
- 支持 Ctrl+C/V 复制粘贴跨平台传输




## 如何使用

安装

```bash
>pip install text_blind_watermark
```


### 把信息不可见地嵌入到文本中

```python
from text_blind_watermark import TextBlindWatermark

password = b"p@ssw0rd"
watermark = b"This is watermark"
original_text_file = 'files/file_txt.txt'
file_with_watermark = 'files/file_txt_with_watermark.txt'

with open(original_text_file, 'r') as f:
    text = f.read()

twm = TextBlindWatermark(pwd=password)

# 添加水印到文本中
text_with_wm = twm.add_wm_rnd(text=text, wm=watermark)

# 保存到新文件
with open(file_with_watermark, 'w') as f:
    f.write(text_with_wm)
```


### 从文本中提取不可见的信息

```python
from text_blind_watermark import TextBlindWatermark

password = b"p@ssw0rd"
file_with_watermark = 'files/file_txt_with_watermark.txt'

with open(file_with_watermark, 'r') as f:
    text_with_wm_new = f.read()

twm = TextBlindWatermark(pwd=password)
watermark_extract = twm.extract(text_with_wm_new)
print(watermark_extract)
```

>This is a watermark


## 常见问题

### 在 Word 里复制后为什么解密失败？在记事本里为什么显示成方框？

- 水印用两个零宽字符表示 0 和 1，默认是 `U+2060`（WORD JOINER）和 `U+2061`（FUNCTION APPLICATION）。
- 旧版本用 `U+FEFF` 表示 1。Word 会把 `U+FEFF` 当作 BOM 丢弃，复制后所有 1 位都丢了，解密只能得到错误结果；`U+200B`、`U+200C`、`U+200D` 同样会被 Word 在复制时丢弃。现在默认改用 `U+2061`，在 Word 里复制/粘贴后水印仍然完整；用默认参数也仍然能提取旧版本生成的文本。
- 记事本、Sublime 等编辑器可能把零宽字符显示成小方框，这是编辑器自身的显示方式，不影响内容。只要是从文件复制粘贴，而不是手动重新输入，水印就能保留。
- 需要自定义字符时可以用 `TextBlindWatermark(pwd, chr0=..., chr1=...)`，但 Word 场景请避开上面提到的四个会被丢弃的字符。


## 相关项目

HideInfo：[https://github.com/guofei9987/HideInfo](https://github.com/guofei9987/HideInfo)


| 算法   | 说明                |
|------|-------------------|
| [幻影坦克](https://github.com/guofei9987/HideInfo/blob/main/example/example_mirage_tank.py) | 使图片在不同的背景下显示不同的图片 |
| [化物为图](https://github.com/guofei9987/HideInfo/blob/main/example/example_hide_as_img.py) | 把数据以图片形式存放        |
| [藏物于图](https://github.com/guofei9987/HideInfo/blob/main/example/example_hide_in_img.py) | 把数据藏在一个图片中          |
| [图种](https://github.com/guofei9987/HideInfo/blob/main/example/example_img_seed.py)   | 把图片和文件黏在一起，并存为图片  |
| [EXIF](https://github.com/guofei9987/HideInfo/blob/main/example/example_img_exif.py) | 把一段信息放到图片的EXIF中   |
| [化物为音](https://github.com/guofei9987/HideInfo/blob/main/example/example_hide_as_music.py) | 把数据以音频的形式存放       |
| [藏物于音](https://github.com/guofei9987/HideInfo/blob/main/example/example_hide_in_music.py) | 把数据隐藏在一个音频中       |
| [化物为文](https://github.com/guofei9987/HideInfo/blob/main/example/example_hide_as_txt.py) | 把数据以文本文件的形式存放 |
| [藏物于文](https://github.com/guofei9987/HideInfo/blob/main/example/example_hide_in_txt.py) | 把数据隐藏在一段文本中 |

