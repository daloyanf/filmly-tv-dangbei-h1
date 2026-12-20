#!/usr/bin/env python3
"""修 VpuScorer.getVpuScore 在 API19 上调用 getVideoCapabilities 导致的启动闪退（幂等）。

背景：DeviceProfiler.evaluate -> VpuScorer.getVpuScore 会在后台协程里探测 HEVC
硬件能力，直接调用 `MediaCodecInfo$CodecCapabilities.getVideoCapabilities()`
（API21+）。4.4 上抛 `NoSuchMethodError`，它不是 Exception，外层 catch 接不住，
进程在进入首页几秒后直接退出；且评分结果来不及写入缓存，之后每次启动都复现。
tree.patch 只把 `c/n` 里同类调用改成了 null，漏了这里。

修法：与 `c/n` 一致，在 API19 上把 VideoCapabilities 视为不可用（null），跳过
isSizeSupported / areSizeAndRateSupported 探测；其余评分逻辑不变。

用法：python3 fix_vpuscorer.py <dec目录>
"""
import sys

VPU = "smali_classes3/org/videolan/libvlc/cache/strategy/VpuScorer.smali"

OLD = (
    "    invoke-virtual/range {v20 .. v20}, Landroid/media/MediaCodecInfo$CodecCapabilities;->getVideoCapabilities()Landroid/media/MediaCodecInfo$VideoCapabilities;\n"
    "\n"
    "    .line 283\n"
    "    .line 284\n"
    "    .line 285\n"
    "    move-result-object v0\n"
)
NEW = (
    "    const/4 v0, 0x0\n"
    "\n"
    "    .line 283\n"
    "    .line 284\n"
    "    .line 285\n"
    "    nop\n"
)
MARK = "const/4 v0, 0x0\n\n    .line 283\n"


def main():
    if len(sys.argv) != 2:
        sys.exit("用法: fix_vpuscorer.py <dec目录>")
    path = sys.argv[1].rstrip("/") + "/" + VPU
    s = open(path, encoding="utf-8").read()
    if MARK in s and "CodecCapabilities;->getVideoCapabilities" not in s:
        print("fix_vpuscorer: 已修补，跳过")
        return
    if s.count(OLD) != 1:
        sys.exit(
            "fix_vpuscorer: VpuScorer.smali 锚点匹配 %d 次（期望 1）"
            % s.count(OLD)
        )
    s = s.replace(OLD, NEW, 1)
    if "CodecCapabilities;->getVideoCapabilities" in s:
        sys.exit("fix_vpuscorer: 替换后仍残留 getVideoCapabilities 调用")
    with open(path, "w", encoding="utf-8") as f:
        f.write(s)
    print("fix_vpuscorer: VpuScorer.getVpuScore 跳过 API21 VideoCapabilities 探测")


if __name__ == "__main__":
    main()
