# Filmcraft 0.1.6 插件包

选择 [filmcraft-0.1.6.zip](plugin-packages/filmcraft-0.1.6.zip) 导入插件，或从 [插件源码](plugins/filmcraft/) 使用。两种入口均包含 Filmcraft 四个工作流和 MotionHarness、Video Shotcraft 两项配套技能。

使用 `filmcraft-product-film` 设计或重剪产品宣传片。先选观众要亲眼看到的产品变化，再用短试片对照取景和切点。有参考片时，和当前试片放在同一轮审看中。使用 `filmcraft-video` 制作成片，按任务调用 `filmcraft-audio` 与 `filmcraft-review`。

制作环境需提供 Python 3、MotionHarness CLI（`mh`）、FFmpeg 和 ffprobe。使用 Remotion 模板或工作台时，另按对应工程安装 Node.js 依赖。当前运行时说明可通过 `mh skill` 查看。

从仓库执行 `python3 scripts/verify_bundle.py` 可检查 ZIP、源码、技能入口与文件哈希。0.1.1 时代的原始来源记录见 [DISTRIBUTION-MANIFEST.json](DISTRIBUTION-MANIFEST.json)，素材署名与许可见 [第三方资源说明](THIRD_PARTY_NOTICES.md)。
