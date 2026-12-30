# 工程与验收

这些路径用于接续旧项目。换机器时从用户指定的项目根目录按文件名定位。Skill 附带四张审片参考图与只读检查工具，原始视频、音频、产品图、字体和工程另存。

## 找到正确素材

| 位置 | 用途 |
| --- | --- |
| `~/Documents/Codex/2026-12-24/new-chat` | 原工作区。下文的 `work/`、`outputs/` 以它为根。 |
| `/Volumes/T7/2026.12.21 RCS V1.0 项目` | 项目盘。`8.成片输出` 含第一版、Aco、中文终版和两个英文导出。`1.视频素材` 含英文字幕参考片、ProRes 与 PSD。 |
| 项目盘 `1.视频素材/录频` | 任务编排、任务下发-监控大屏-动态、监控大屏-静态，各有中英文版。按任务和语种选对应文件。 |
| 项目盘 `2.照片素材` | T300 产品白底及透明底图、MP2000 猛犸产品透明底图、T600 潜伏式图示。核对底盘、立柱、前后方向和货叉。 |
| 项目盘 `4.音频文件` | 项目 1–4 口播与剪辑，`12.30` 目录有英文候选音频。用“(4)编排与下发”确定网页段原始节拍。 |
| `~/Downloads` | 若仍在本机，取 `PUDU T600成片-Clean.mp4` 约 29 秒看交叉避让。取 `普渡猛犸无人叉车宣传视频-4k-纯净版.mp4` 核对插取。 |

先查看实际输入、链接指向、可用空间和编码器。若素材盘未挂载，优先复用工作区的可读版本和已渲染层。缺关键素材时明确哪些能重做、哪些必须依赖原件。参考帧只作视觉对照。

## 中文改版

**基准目录**　`outputs/PUDU-RCS-Aco-T300跟拍与原版监控/`。无角标无字幕、无左上角标、带角标和字幕的完整预览为三份不同文件。`剪辑定位.md` 描述的是带叠层预览。`原尺寸画面/` 有 37.00、38.63、44.60、49.83、53.80 秒的对照图。

**重绘包**　同目录 `PUDU-RCS-T300跟拍与原版监控-代码工程.zip` 包含四个镜头的预渲染层与代码。将副本解到新目录，保持 `PUDU-RCS/rcs`、`arrival` 和 `webicons` 为同级。原机使用 macOS、Python 3.12、NumPy 2、Pillow、skia-python 144.1、支持 VideoToolbox 的 FFmpeg。完整重绘约需 20 GB 临时空间。先在副本的 `rcs` 目录用 `python3 check.py` 试渲关键帧，再按需执行 `python3 render.py ending`，也可选 `intro`、`web` 或 `monitor`。结果写入 `rcs/delivery`，同名文件会更新。

| 参数 | 源片入点 | 帧长 | 主要修改处 |
| --- | --- | --- | --- |
| intro | 0，00:00:00:00 | 166 | `film.py`、`display.py`、`return_route.py`，已内置 1.2 倍采样 |
| web | 431，00:00:14:11 | 466 | `web.py`、`webart.py`、`webnav.py`，检查单次配置、两点派发和列表 |
| monitor | 897，00:00:29:27 | 456 | `film.py` 的 follow、`transit.py` 和 `display.py`，三车与 T300 跟拍 |
| ending | 1359，00:00:45:09 | 315 | `compose.py` 运镜与文案，`dispatch.py` 网页及监控，`job.py`、`stage.py` 叉取，`return_route.py`、`effects.py` 回充 |

四段都是 1080p、30 fps、Rec.709 的无声 ProRes 422 HQ。早一版 `outputs/PUDU-RCS-Aco-MP2000叉取与回充优化/无声ProRes-替换镜头/` 可取 01 和 02。03、05 用基准目录的替换镜头。勿混入旧的中段叉取镜头。这里的编号与英文六段独立编号。

**合成边界**　四个替换镜头包含余量，未包含整条音轨、双车功能段、所有过渡与尾标。中文净版合成见 `work/t300cut/nocaps/export.py`，另依赖 `work/aco`、`nocorner`、原剪辑和 `work/outputs/PUDU-RCS-任务管理-ProRes422HQ.mov`。网页第 897 帧与监控素材起点共用转场，净版从 898 帧取监控。1353–1358 帧是拉远转场，1359–1361 帧还要保留镜头过渡。别把四个 MOV 首尾硬拼。只做审片或导出净版时，优先用已有正确整片。

**素材复用**　`work/forward/Warehouse.blend` 是后期仓库场景，`work/t300cut/scene` 通过符号链接指向 `work/forward/scene`。复制后先确认真实写入位置，避免改动共享缓存。`work/arrival` 是 8 秒全车到站，`work/blue` 是 10 秒任务管理，`work/webicons` 的 4K 版主要用于图标与旧镜头对照。单改轨迹、文字、UI 可复用相机匹配的渲染层。必要时才用 Blender 重建模型、照明或举升序列。

## 英文改版

`outputs/PUDU-RCS-V1.0-EN-Montserrat/` 内有完整 MP4、六格预览，以及 `ProRes-422-HQ/` 下六段无声 MOV 与英文原轨 WAV。WAV 是 44.1 kHz、24 bit、立体声，每声道 2,065,350 个采样。`VO-review/` 是听审片段。配音选用情况见[声音记录](language.md)。

英文工程在 `work/enfilm`。改动前先核对 `ref/vo.mp4`、`static.mp4`、`edit.mp4`、`dispatch.mp4` 的真实路径。原字体在 `/Library/Fonts/Montserrat/static/` 和 `/Library/Fonts/HarmonyOS Sans 2/HarmonyOS_Sans_SC/`。原工作区的 `work/graphics` 有 macOS Python 3.12 版 Skia，换平台应使用相容构建。

- `screen/run.py` 重算开场和监控，`feature/assemble.py` 重算任务管理，`feature/join.py` 负责前两段衔接。`web/web.py` 重绘网页，`ending/render.py` 负责系统落版的连续变速。
- `finish.py` 的 clips 表定义实际边界。`build` 组合最新帧，`mp4` 用原英语参考片的 AAC，`stems` 生成六段和 WAV。还依赖中文净版第 1359–1361 帧、英文源尾标以及跨目录渲染层。若用户要求替换配音，需单独调整音频输入和比对对象。
- 保持渲染目录和源文件为独立副本，修改后清查旧帧软链接及时间戳。`audit.py` 比对六段、整片、时码、音频，`publish.py` 只复制尚未存在的目标。不要把旧日志和缓存当作新交付的证明。

## 交付前验证

1. **核对运动。** 条件允许时按 240 Hz 在世界坐标采样位置、朝向与含货外轮廓。检查相邻车辆、货架、转弯半径、让行起停、终点误差、速度突变与状态切换。再逐帧看实际画面，尤其是拉远时看似倒车或停住的问题。旧工程有 `work/arrival/check_timing.py`、`geometry_check.py`、`work/t300cut/validate.py` 和 `work/enfilm/ending/verify_end.py` 可参考。后者会写审片图，应用在副本中。
2. **核对界面。** 按帧检查光标落点、配置次数、任务编号、车型、计数、电量、进度和状态的先后。中英版分别测量文本宽度与安全区。无角标无字幕版重点检查左上、下方、转场与尾标。不能只统计亮点，白色网页很容易误报。
3. **核对媒体。** 用下方脚本全片解码，再检查真实音画同步、帧色彩、接口切点与规定声道。若提供分段，逐段核对时码、首尾帧和总覆盖。音频无改动时可比对原音频包。换过配音则核听句界、峰值、衔接、混音和尾音。
4. **最终回看。** 用原速从头到尾检查实际导出，再慢放可疑区间。定位到问题帧后修正并重导相关片段，重新核对受影响的整片。交付说明写实测结果，区分“解码通过”“抽查了画面”和“全片回看”。只执行了脚本时不能称已看完全片。

### 只读检查脚本

从 Skill 根目录运行 `scripts/check_cut.py`，需要 Python 3.9+、带 showinfo、signalstats 与 metadata 滤镜的 FFmpeg 6+。示例中的变量按实际文件路径赋值。脚本只向标准输出写 JSON。

```sh
python3 scripts/check_cut.py "$EN_FULL" --preset en --same-audio-as "$EN_REFERENCE"
python3 scripts/check_cut.py "$ZH_CLEAN" --preset zh
python3 scripts/check_cut.py "$ZH_ENDING" --preset zh05
python3 scripts/check_cut.py "$YIELD_MOV" --preset yield --audio no
python3 scripts/check_cut.py "$CUSTOM" --size 3840x2160 --fps 30 --frames 1762 --audio yes
```

- `zh`、`en` 用于工作区带声整片，`zh03`、`zh05`、`en01` 到 `en06` 用于无声母版，`yield` 用于 240 帧独立片。预设均以 1080p、30 fps、BT.709 为基准。其他版本使用精确参数，或只给文件先实测。`--same-audio-as` 只用于原封复制的第一条音轨。
- 退出码 0 表示所设媒体条件通过，1 表示不符，2 表示检查未能完成。`bad_pts_frames` 为时间戳异常。`review_only_inclusive_frames` 的低运动、疑似单帧停顿与暗场只用于定位，区间两端都包含。英文代码版 300–301、652、1308–1311、1375–1404 附近存在转场或黑场。8 秒版尾部静止有设计目的。
- 缩略亮度差无法证明局部运动顺畅，脚本也不判断字幕、角标、发音、人物或机器人行为。关键动作要看相邻画面，不能靠脚本直接删帧。
