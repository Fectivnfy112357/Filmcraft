# MotionHarness 踩坑清单

全部在 Ubuntu 26.04 / Node 26.8.1 / `@motionharness/cli@0.1.5` / three 0.180.0 上实测。
标 **[验证]** 的是有具体产出物作证的，标 **[推断]** 的是从代码读出来的。

## 安装与环境

**Linux 有官方包，但只声明支持 Ubuntu 24.04 x64。** 平台二进制是预编译的
`@motionharness/cli-linux-x64`（约 62MB），**没有 install 脚本**，不需要放行原生模块构建。
Ubuntu 26.04 上实测可用。

**`mh doctor` 的输出里有几项值得记：**
- `exportCapabilities.proRes === true` → ProRes 422/HQ/4444/XQ 可用（走 `prores_ks`）
- `mediaTools.ffmpeg` / `ffprobe` 必须非 null，否则 PNG 序列之外的格式和音频都出不来
- `buildValidated: false` 是正常的，不是错误

**`mh update` 有 bug** —— 直接返回 `{"error":"Invalid npm version"}`。
不影响使用，用 `npm install -g @motionharness/cli@latest` 代替即可。**[验证]**

**运行时缓存在 `~/Library/Caches/mh/runtime/<sha>/`** —— 注意在 Linux 上也是这个 macOS 风格路径，
不是 `~/.cache`。约 214MB。指南、SDK、node_modules 都在里面。

## 工程脚手架

**Pro 脚手架给的是 `src/project.ts`，写 JSX 会直接报错。**
错误信息很明确（`JSX requires a .tsx file`），但改完文件名还要同步改 `mh.json` 的 `entry`。**[验证]**

**Standard 和 Pro 的取舍：**
- Standard：任意技术栈（DOM/Canvas/SVG/Three/框架），`mh.json` 里给 `width/height/fps/duration`，
  场景导出一个 `{ prepareFrame(time), dispose() }` 对象
- Pro：React + `@motionharness/sdk`，有实例/图层/参数/关键帧/曲线，Studio 里可编辑

要给用户「能在 Studio 里拖能调」就必须 Pro。只是交付一段 mp4，Standard 自由度更大。

## Three.js 集成

**SDK 不打包 three。** `@motionharness/sdk/three` 只导出 `ThreeCanvas` 组件，
three / @react-three/fiber 得自己装，**版本必须是运行时里的那两个**：

```bash
# 运行时里的版本（照抄，别装 latest）
ls ~/Library/Caches/mh/runtime/*/node_modules/three/package.json
# three 0.180.0 / @react-three/fiber 9.8.1（r3f peer 里写死了 react 19.2.8 + three 0.180.0）
pnpm add three@0.180.0 @react-three/fiber@9.8.1 --ignore-workspace
pnpm add -D @types/three@0.180.0 --ignore-workspace
```

**不装 `@types/three` 会编译失败**，报 `TS7016: Could not find a declaration file for module 'three'`。**[验证]**

**`ThreeCanvas` 的 props 只放行 `camera` / `orthographic` / `shadows` / `linear` / `flat`。**
`frameloop`、`gl`、`onCreated` 这些 r3f 常用项不在允许列表里，传了会被类型拒绝。
渲染循环、DPR、renderer 归宿主所有 —— 想要固定相机就写个 `useThree()` 组件在 `useFrame` 里改。

**WebGL/WebGL2 在无头渲染里正常。** `mh preview` 和 `mh render` 都能出图，不需要开窗口。**[验证]**

## 材质与光照

**亮白环境 + 纯金属 = 白泡泡。** 用 `RoomEnvironment` 配 `metalness:1, roughness:0.08`，
出来是一坨过曝的白球，没有任何质感。**[验证]**

自建环境才对：`Scene` + 黑底 + 十几块细长自发光面板，面板颜色用 `setRGB` 给 >1 的 HDR 值，
再 `PMREMGenerator.fromScene(scene, 0.02)` 生成 `scene.environment`。

**面板尺寸决定反射形态。**
- 大面板（几米见方）→ PMREM 下来是几块死色块，贴在球面上很难看 **[验证]**
- 细条（0.1~0.2 宽 × 6~16 长）→ 才是经典的镀铬条纹 **[验证]**

条越多越好，靠循环生成偏移，别手写三五块。

**顶点位移必须重算法线。** 只改 `position` 不改 `normal`，高光会像贴在球面上滑动，
看起来像"带花纹的光滑球"而不是"起伏的金属"。球面局部切线坐标系做有限差分：

```glsl
vec3 n = normalize(p);
vec3 up = abs(n.y) < 0.92 ? vec3(0.0,1.0,0.0) : vec3(1.0,0.0,0.0);
vec3 t = normalize(cross(n, up));
vec3 b = normalize(cross(n, t));
float e = 0.03;
vec3 p0 = mhPos(p);
vec3 p1 = mhPos(normalize(p + t * e));
vec3 p2 = mhPos(normalize(p + b * e));
vec3 candidate = normalize(cross(p1 - p0, p2 - p0));
return dot(candidate, n) < 0.0 ? -candidate : candidate;   // 保证朝外
```

注入点：替换 `#include <beginnormal_vertex>`（定义 `objectNormal`）和
`#include <begin_vertex>`（定义 `transformed`）。前者必须在前，否则法线拿不到位移。

**给 `customProgramCacheKey` 一个固定字符串**，否则共享材质会重复编译。

**噪声频率决定形体。** 低频成分过多 → 像土豆/小行星；全高频 → 反射碎成迷彩。
中频为主（权重约 0.6/0.3/0.1，基频 1.3~2.1），振幅 0.10~0.14 最像液态金属。**[验证]**

## 动画正确性

**物体出场别推向镜头。** 让 z 从负值推到 +4（相机在 4.55）会穿过近裁面穿插，
而且**物体仍在场景里**，导致之后整部片子的每个镜头边缘都挂着一块巨大模糊色块。
这个 bug 单看某一帧很容易漏，必须通检接触表。**[验证]**

正确做法：原地放大 + 淡出，或者满足条件后 `group.visible = false`。

**`material.transparent` 不要运行时翻转。** 中途改这个开关不触发重新编译，
淡出行为不可预期。创建时就 `transparent: true, opacity: 1`。**[验证]**

**切换章节的闪光别给太大。** 加白 0.45 会把整帧糊成灰，看起来像渲染失败而不是闪光。
0.15 左右、持续 0.18 秒以内才像"闪"。**[验证]**

**一切是绝对项目秒的纯函数。** 不许有内部计时器、增量累加、`performance.now()`。
预览会跳帧采样，导出逐帧跑，任何状态依赖都会让两者对不上。

## 预览与验收

**`--times` 和 `--output` 互斥。** 一帧用 `--time X --output Y`；多帧用 `--times [...] --output-dir D`。**[验证]**

**接触表按 4 倍缩图，1px 细线和小编号会消失。** 判断网格准没准、描边粗细、小字可读性，
必须单独出全尺寸帧。曾因为只看接触表差点误判网格"没渲染"。**[验证]**

**验收要看编码后的文件，不是源码帧。**

```bash
mh preview --file .tmp/v1.mp4 --times '[0,0.5,1]' --contact-sheet
```

它能报时长、编码、音轨电平和丢帧，但**不能**判断听感和观感——那些要么真听真看，要么如实说未验证。

## 性能

1080p 约 **3 帧/秒**；`motionBlur.samples` 基本线性乘上去。**[验证]**

| 场景 | 实测 |
|---|---|
| 20s / 600 帧，无运动模糊 | ~3.5 分钟 |
| 2s / 60 帧，`samples:4` | 58 秒 |
| 20s / 600 帧，`samples:4, shutterAngle:180` | **7 分 56 秒** |

开渲长片前先渲 2 秒片段测时，别直接上全片。

## 其他

- `.tmp/` 不进 checkpoint、不进 `.vmg` 打包 —— 中间产物都放那儿，交付物另存 `out/`
- `mh close` 只在用户明确要求关闭或排障时用，别当清理动作（会把 Studio 会话断掉）
- `mh studio sessions` 查已连接的 Studio，`mh status` 拿 URL
- Pro 工程改文案后，`useRefArray` 这类按字数的 ref 数组要跟着字数走，否则换字数会错位
