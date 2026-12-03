---
name: motionharness
description: 用 MotionHarness（帧驭 / mh）制作动效视频时的操作指南。当用户提到 MotionHarness、帧驭、mh、movion harness，或要做 MG 动效片、动态海报、kinetic typography、产品动画、带音轨的短视频成片时使用。也用于排查 mh 项目打不开、渲染报错、Three.js/WebGL 在无头渲染里不工作等问题。注意：这是独立套件，不是 DSH 插件，也不是 DrawAI 画布。
---

# MotionHarness 动效制作

MotionHarness 是一套独立的 AI 动效套件：CLI (`mh`) + 浏览器 Studio + 无头渲染。
**它不是 DSH 插件**，不走 `dsh plugin` 安装，也不在 DrawAI 画布里。
做动效视频时它是 DrawAI 之外的另一个选项——两者别混。

## 第一步：读官方指南，不要凭记忆写

MotionHarness 自带一套权威指南，但它在运行时缓存里、按哈希分目录，**路径会随升级变化**。
永远通过命令读，不要硬编码路径：

```bash
mh skill                                       # 主指南（Standard 全流程）
mh skill --list                                # 列出所有参考文档与章节
mh skill --reference pro                       # Pro 工程（图层/参数/关键帧）
mh skill --reference rendering --section Rendering   # 按章节读
```

要直接读文件（比如完整啃 Pro 的 authoring 参考），先解析出目录：

```bash
bash scripts/guide.sh        # 打印指南根目录的绝对路径
```

判定工程类型：新工程默认 **Standard**（任意技术栈：Canvas/SVG/Three/DOM，无图层模型），
`--type pro` 才是 **Pro**（React + SDK，有可编辑图层、参数、关键帧）。
用户要"在 Studio 里能拖能调"就必须 Pro；只是一段成片，Standard 更省事。

## 主循环

```bash
mh new <dir> --type pro        # 或省略 --type 建 Standard；会顺带装依赖
cd <dir>                       # 之后所有命令在这个目录下跑
# 改源码 → 看帧 → 再改
mh preview --time 1.5 --output .tmp/f1.png
mh preview --times '[0,2,4]' --contact-sheet --output-dir .tmp/sheet1
mh render .tmp/v1.mp4          # 扩展名决定格式：mp4/mov/gif/webp/apng/png/.zip/wav
mh preview --file .tmp/v1.mp4 --times '[0,3]' --contact-sheet   # 验收编码后的文件
```

`mh open` 打开 Studio 给用户看；`preview` / `render` 全程无头，**不要**去开用户的页面。
`.tmp/` 不进 checkpoint 也不进打包，预览/中间产物都放那儿。

## 本机验证过的硬事实（省你重走）

**无头渲染里 WebGL 可用。** WebGL2 和 Three.js 都能在 `mh preview` / `mh render` 里正常出图，
不需要打开浏览器窗口。

**Three.js 要自己装，版本必须对齐运行时。** SDK 只提供 `@motionharness/sdk/three` 的
`ThreeCanvas`，不打包 three 本身：

```bash
# 先看运行时里是什么版本，照抄
ls <runtime>/node_modules/three/package.json
pnpm add three@0.180.0 @react-three/fiber@9.8.1 --ignore-workspace
pnpm add -D @types/three@0.180.0 --ignore-workspace   # 不装 tsc 会报 three 无类型
```

**写 JSX 就必须是 `.tsx`**，并且改 `mh.json` 的 `entry`。脚手架给的 `src/project.ts` 是纯 TS。

**`--times` 和 `--output` 互斥。** 一帧用 `--time X --output Y`，多帧用 `--times [...] --output-dir D`。

**接触表会缩图 4 倍，1px 细线会消失。** 判断网格、细描边、小字这类东西必须单独出全尺寸帧。

**渲染速度量级**：1080p 约 3 帧/秒；`motionBlur` 的 `samples` 直接乘上去。
20 秒 / 600 帧，`samples:4` 约 8 分钟。开渲前先用 2 秒片段测时。

## 视觉质量的坑（都踩过）

**环境贴图决定金属质感。** 用 `RoomEnvironment`（亮白棚）配 `metalness:1` 会渲成一坨白泡泡。
自建环境：黑底 + 十几条细长自发光灯带（`MeshBasicMaterial`，颜色值 >1 走 HDR），
再 `PMREMGenerator.fromScene()`。**大面板会映成死色块，只有细条才是条纹反射。**

**顶点位移要重算法线。** `onBeforeCompile` 里改 `position` 而不改 `normal`，金属反射会像贴在球上滑动。
用球面局部切线坐标系做有限差分重算：

```glsl
vec3 n = normalize(p);
vec3 t = normalize(cross(n, up)), b = normalize(cross(n, t));
vec3 p0 = mhPos(p), p1 = mhPos(normalize(p + t*e)), p2 = mhPos(normalize(p + b*e));
objectNormal = normalize(cross(p1-p0, p2-p0));
```

替换 `#include <beginnormal_vertex>` 和 `#include <begin_vertex>` 两处；
`customProgramCacheKey` 给个固定字符串避免重复编译。

**出场别把物体推向镜头。** 对象 z 越过相机近裁面会穿插，而且因为还在场景里，
之后整部片子每个镜头都会挂着一块巨大的模糊色块。收尾要"原地放大+淡出"或直接 `visible=false`。

**`material.transparent` 不要中途翻转。** 运行时改这个开关不会触发重新编译，
淡出行为会不符合预期。创建时就设成 `transparent: true, opacity: 1`。

**一切都必须是时间的纯函数。** `useFrame(({time}) => ...)` 里的 `time` 是绝对项目秒。
不许用内部计时器或增量累加——预览跳帧和导出逐帧会跟播放对不上。

## 交付

1. 关键帧全尺寸看一遍 + 运动段看编码后的片子（`mh preview --file`）
2. 完成后导到 `out/`（不要只在 `.tmp/` 里给用户）
3. `mh checkpoint create "<说明>"` 存里程碑，可回滚
4. `mh status` 拿 Studio URL 给用户
5. 汇报里写清楚：渲染参数、耗时、哪些检查做了、哪些没做（听感/观感这类不能靠静帧断言）

## 参考

- `scripts/guide.sh` — 解析并打印官方指南目录（路径随运行时变化）
- `references/gotchas.md` — 本机踩坑清单的完整版
