# BoxCutter Blender 5.3 中文适配版

基于 BoxCutter 720.3.2 的中文适配版。v0.0.1 修复了 Blender 5.3 中无法正常切割的问题，并汉化了工具栏、切割助手和常用设置。

[下载 v0.0.1 插件安装包](https://github.com/1440358804/BoxCutter-Blender-5.3-CN/releases/tag/v0.0.1)

## 安装

1. 在 Blender 偏好设置中禁用旧版 BoxCutter。
2. 在「插件」页面选择「从磁盘安装」，选中 Release 中下载的 ZIP。
3. 启用「BoxCutter 720.3.2（Blender 5.3 中文适配版）」。在 3D 视图中，按 **Alt + W** 激活工具，按 **D** 打开切割助手。

在 Windows 上的 Blender 5.3.1 中验证了 21 个用例，覆盖矩形、圆形、多边形、编辑模式、切片、倒角、阵列和同时启用 Hard Ops 9 时的切割。完整结果见[适配说明与测试记录](docs/适配说明_Blender_5.3_v0.0.1.md)。

![中文版切割实测](docs/切割结果_Blender_5.3_v0.0.1.png)

源码位于 [BoxCutter](BoxCutter) 目录，原作者为 AR、MX、proxe 和 Neerhom。许可证见 [LICENSE](LICENSE)。
