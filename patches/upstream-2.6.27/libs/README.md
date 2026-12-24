# libs/：构建用的 5 个原生库

这 5 个 `.so` 随 `main` 入库，`../patch_libs.py` 构建时直接从这里读取；不再依赖
v1.5.2 发布包。

| 文件 | 来源 |
| --- | --- |
| `libvlc.so` | 官方 VLC for Android 3.6.2，armeabi-v7a |
| `libvlcjni.so` | 官方 VLC for Android 3.6.2，armeabi-v7a |
| `libc++_shared.so` | 官方 VLC for Android 3.6.2，armeabi-v7a |
| `libcompat.so` | 本项目 2.6.22 时期的历史垫片（`libcompat.c` 源码见仓库根 `shim/`） |
| `libcompatshim.so` | 本项目 2.6.22 时期的历史垫片（只保留了二进制，源码未留存） |

VLC 三库的版权与许可证归 VideoLAN 及其贡献者所有；`libcompat` / `libcompatshim`
是本项目的历史兼容库。它们均按原样提供，仅用于在当贝 H1（Android 4.4.2）上构建和
运行本项目。

## 校验值

```
d0c4a408fbb3c9e01641e79885959f6d3cbb6f58d4efcc156eab3640e8a49bbf  libvlc.so
8a3a4fbf8b200f87ef0c13b479c2f70449030aaa56ea6e8e40e1c6f42d1b6f55  libvlcjni.so
092a44574c247982e265743acb1227e11a2f079a765814fef1b627dbfb2b79d5  libc++_shared.so
37da23503625859936df96de0b18f67684ea353e9734a873c5388e14b4b5550f  libcompat.so
2b40bdc747631ed14d7beb6b7e2f82be6f0056360dcae678bbd176c2e0be9939  libcompatshim.so
```

`../patch_libs.py` 会在拷贝前逐个校验上表 sha256，并在注入 NEEDED 后校验 8 个
目标库的 sha256。更换其中任何文件时，要同步 `patch_libs.py` 里的 `LIBS_SHA256`
以及 `verify_tree.py` 的基线/修复后摘要。
