# shim/

`libcompat.c` 是 2.6.22 时期 `libcompat.so` 的源码，随 `main` 保留作参考和重建依据。
`build.sh` 是它当时的交叉编译脚本（需要 Zig 0.13 和设备 libc 快照）。

v1.6.x 的构建不编译这里的源码，直接使用
`patches/upstream-2.6.27/libs/libcompat.so`；同目录的 `libcompatshim.so` 只保留了历史
二进制，没有源码。两者的清单、来源和 sha256 见
[`patches/upstream-2.6.27/libs/README.md`](../patches/upstream-2.6.27/libs/README.md)。
