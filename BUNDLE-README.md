# Filmcraft 0.1.1 与外部技能资源

## 安装对象

导入插件时选择内层 `plugin-packages/filmcraft-0.1.1.zip`。
`plugins/filmcraft/` 是同一插件的展开源码，不要将整个综合资源 ZIP 当作单个插件上传。
将 `external-skills/motionharness/` 和 `external-skills/video-shotcraft/` 安装到你明确选择的宿主技能目录，或将环境变量 `FILMCRAFT_SKILL_ROOTS` 指向解压后的 `external-skills` 绝对路径。

## 0.1.1 的制作流程

完整产品片分别设计元素动作、取景轨迹、产品状态变化和镜间接续；制作前研究准确镜头卡/demo，自创路线同样给具体轨迹。
新片或结构/运镜重做先验证代表性产品运动样片，再扩展整片。自主模式自行检查并继续，只设计任务不渲染。
审查先检查 M1–M5，再查字号、音效与文件属性；镜头设计和技术交付分开结论。重复图文换页主导产品段落时镜头设计不通过，缺少实际动态观察时流畅度未验证。
允许必要的读图、品牌停留和固定机位；不以持续漂移、微缩放、全片斜拍或装饰性反射代替镜头表达。

## 依赖与来源

仅 Filmcraft 更新到 0.1.1；外部技能及 MotionHarness 官方指南完整沿用 2026-11-13 综合资源包中经校验的同一快照，本次没有升级第三方技能。
保留其原有 LICENSE、来源与素材 attribution，实际使用遵循对应说明。运行时以当前 `mh skill` 文档为准。
需要单独安装 Python 3、MotionHarness CLI（mh）、FFmpeg/ffprobe，以及所用模板或工作台的项目依赖；本包不是完整离线运行时。
依赖预检示例：`python3 plugins/filmcraft/skills/filmcraft-video/scripts/discover_dependencies.py --skill-root /绝对路径/external-skills --require-render --require-shotcraft`。

保留了技能文档、镜头卡、Gallery、示例/模板/工作台源码和原始配套素材；不包含 node_modules、机器生成索引、工作台用户项目、个人录屏、日志、缓存或账户凭证。
逐文件 SHA-256 与来源见 MANIFEST.json。本资源快照不代表跨机器安装或新成片质量已完成验收。
