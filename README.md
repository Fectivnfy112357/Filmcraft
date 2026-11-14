# Filmcraft · 影片工坊

从网页、产品与真实素材，制作有故事、有设计、有流畅运镜的视频。

Filmcraft 将产品理解、故事线、镜头设计、原创动画、声音与独立审片连成一个制作流程。它组合 **Video Shotcraft 的创作方法**与 **MotionHarness 的本地制作能力**，重点解决产品视频容易变成截图拼接、元素动效 PPT，以及抽象画面与产品脱节的问题。

当前插件版本：**0.1.1**。本仓库包含插件、两个完整依赖技能快照及参考资源，克隆后可直接交给具有本地文件和命令执行能力的 agent 使用。

## 三个可组合的技能

| 技能 | 负责内容 | 入口 |
| --- | --- | --- |
| `filmcraft-video` | 从产品研究、分镜设计到实际制作与交付；也支持先设计或修改已有画面 | [SKILL.md](plugins/filmcraft/skills/filmcraft-video/SKILL.md) |
| `filmcraft-audio` | 选配乐、找音效、混音、音画同步，以及保留音效的无配乐版 | [SKILL.md](plugins/filmcraft/skills/filmcraft-audio/SKILL.md) |
| `filmcraft-review` | 独立审查故事、产品证据、运镜、节奏、可读性与交付一致性 | [SKILL.md](plugins/filmcraft/skills/filmcraft-review/SKILL.md) |

## 让视频具有镜头组织

- 先确定真实产品对象、任务与可见状态变化，再安排文案和装饰。
- 分别写清元素动作、取景轨迹、起止景别、阅读停留和下一镜头的接续对象。
- 研究准确的镜头卡和 demo；独立设计也需要具体运动参数和动态验证。
- 新片或结构、运镜重做先制作一段包含产品动作与镜头交接的代表性样片，再扩展整片。自主创作时自行检查并继续；用户要求“先设计”时只交设计。
- 镜头设计与技术交付分别验收。重复图文换页主导产品段落，不能因为成功编码就视为视觉通过。
- 允许必要的读图和品牌停留；持续漂移、微缩放、全片斜拍或装饰性反射不能代替产品表达。

具体方法见 [镜头设计](plugins/filmcraft/skills/filmcraft-video/references/camera-direction.md) 与 [运动验收](plugins/filmcraft/skills/filmcraft-review/references/motion-acceptance.md)。

## 获取和安装

```bash
git clone https://github.com/Fectivnfy112357/Filmcraft.git
cd Filmcraft
```

### Codex 本地插件

在支持 `codex plugin` 的 CLI 中，将当前仓库作为本地 marketplace：

```bash
codex plugin marketplace add .
codex plugin add filmcraft@filmcraft
```

插件包也可直接使用 [filmcraft-0.1.1.zip](plugin-packages/filmcraft-0.1.1.zip)。它与 `plugins/filmcraft/` 是同一插件。依赖技能在插件包外，按下文定位。

### 依赖技能

本仓库已包含完整的技能文档、参考文档、镜头卡、Gallery、示例、模板、工作台源码和原始配套素材：

| 依赖 | 入口 | 职责 |
| --- | --- | --- |
| MotionHarness 技能 | [SKILL.md](external-skills/motionharness/SKILL.md) | 本地实现、Studio、预览、渲染与 checkpoint |
| Video Shotcraft | [SKILL.md](external-skills/video-shotcraft/SKILL.md) | 制作流水线、镜头配方、准确 demo、声音方法与审查 |
| MotionHarness 官方指南快照 | [SKILL.md](reference-snapshots/motionharness-official-guide/SKILL.md) | 随原资源包保留的参考文档；实际运行以当前 `mh skill` 为准 |

可将 `external-skills/` 中的两个目录复制到宿主认可的技能目录；已有同名技能时先核对版本。也可直接使用仓库中的版本：

```bash
export FILMCRAFT_SKILL_ROOTS="$PWD/external-skills"
python3 plugins/filmcraft/skills/filmcraft-video/scripts/discover_dependencies.py \
  --skill-root "$PWD/external-skills" --require-render --require-shotcraft
```

环境变量需要对启动 agent 的进程可见。不同宿主未必自动加载外部目录，提示词中仍应给出准确的 `SKILL.md` 路径。

### 可执行环境

实际渲染需要 **Python 3、Node.js/npm、MotionHarness CLI（`mh`）、FFmpeg 与 ffprobe**。使用 Shotcraft 的 Remotion 模板或工作台时，在相应项目目录按其说明安装 Node 依赖。技能资源不等于完整离线运行时。

MotionHarness CLI 的安装入口在依赖技能中记录为：

```bash
npm install -g @motionharness/cli
mh skill
mh skill --list
```

执行安装遵循当前环境授权；运行时 API、版本及参数以当前官方指南为准。需要 Studio 可拖拽图层时选择 Pro 并实际验证。

## 使用示例

将下面的路径占位符替换为实际克隆目录：

> 使用 `/你的路径/Filmcraft/plugins/filmcraft/skills/filmcraft-video/SKILL.md`，为这个产品页面制作一支30秒现代产品宣传片。依赖技能位于 `/你的路径/Filmcraft/external-skills/`，请读取其中 MotionHarness 和 Video Shotcraft 的完整适用说明。自主完成产品研究、故事线、分镜、代表性运动样片、整片制作、声音与审片，交付 MP4、可编辑工程、素材来源和真实 QA 记录。

其他任务：

- “先设计这支片子的故事线和逐镜头方案，暂不生成素材或渲染。”
- “按已批准分镜继续制作，交付主片和保留音效的无配乐版。”
- “保留现有画面，用 filmcraft-audio 重新选择音乐与拟音。”
- “用 filmcraft-review 自审成片，重点检查产品动作、取景接续和是否像 PPT。”

通常交付主片、保留音效的无配乐版、可编辑工程、素材来源与审片记录。文件解码、帧数及响度检查，与实际观看、听音和创意验收分别记录。

## 资源快照与许可

Filmcraft 为 0.1.1；依赖资源保留 **2026-11-13** 的原始快照，本次公开打包没有升级第三方技能。音乐、历史音效、模板和指南均完整保留。逐文件 SHA-256 见 [DEPENDENCIES.lock.json](DEPENDENCIES.lock.json)，原综合包清单见 [DISTRIBUTION-MANIFEST.json](DISTRIBUTION-MANIFEST.json)。可执行 `python3 scripts/verify_bundle.py` 检查完整性。

Filmcraft 原创内容的许可见 [LICENSE](LICENSE)。第三方代码、素材和工具保留各自许可，见 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)。仓库公开和源码许可不改变音乐、素材及第三方运行时的使用条件。

感谢 [Video Shotcraft](https://github.com/Vincentwei1021/video-shotcraft) 及 MotionHarness。
