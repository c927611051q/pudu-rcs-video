# 中英术语与声音

## 字体与翻版

中文用本机 HarmonyOS Sans SC。英文用 Montserrat，标题、关键按钮和重点数字优先 Bold 700，辅助层级用 Medium 500、Regular 400。字形和字重以实际渲染结果为准，检查字体文件、回退字体、数字宽度和英文大小写。长词优先重排或有意义地分行，缩小字号放在最后。英语标注留足空间，尤其是 Task progress、Returning、Docking 和两行节点名。

录屏提供产品用词与操作证据，原剪辑提供节奏。以下是项目代码版采用的用词和演示命名。新版本界面有变化时，以用户给的对应版本录屏为准。逐一核对导航、页头、空状态、弹窗、提醒、选项、进度、图例和片尾小窗，避免中英混杂。

| 中文 | 英文 |
| --- | --- |
| PUDU RCS V1.0 / 机器人控制系统 | PUDU RCS V1.0 / Robot Control System |
| 灵活配置 / 统一管理 | Flexible Configuration / Unified Management |
| 任务编排 / 任务派发 / 执行监控 | Task Orchestration / Task Dispatch / Real-Time Monitoring |
| 机器人监控大屏 / 仓储区 / 搬运区 | Robot Operation Monitor / Warehouse / Transport |
| 系统在线 / 机器人列表 | System online / Robot List |
| 设备概览 / 设备总数 / 任务进度 | Device overview / Total devices / Task progress |
| 创建任务模板 / 货架循环搬运 / T300-顶升版 | Create Task Template / Shelf Transfer / T300 Lift |
| 开始 / 移动 / 顶升机构抬起 / 顶升机构降下 / 循环 / 结束 | Start / Move / Raise Lifting Mechanism / Lower Lifting Mechanism / Loop / End |
| 检查 / 定位 / 配置 / 目标点位 | Check / Locate / Configure / Target point |
| 待选点位 / 具体点位 / 确定 | Select at dispatch / Specific point / Confirm |
| 检查通过 / 发布 / 模板已启用 | Check passed / Publish / Template enabled |
| 去任务派发 / 新增任务 / 部分机器人 | Go to task dispatch / New task / Selected robots |
| 仓库三楼 / 空箱工作站目标 / 拣选点目标 | Warehouse 3F / Empty Bin Station 02 / Picking Station 07 |
| 已配置 2 / 2、下发任务、任务已创建 | Configured 2 / 2、Dispatch task、Task created |
| 接口触发 / 任务中 / 已完成 | Open API trigger / Running / Completed |
| 空闲 / 待命 / 工作中 / 任务异常 / 设备断连 | Idle / Standby / Working / Task error / Offline |
| 自动回充 / 回充中 / 对接中 / 充电中 | Auto charge / Returning / Docking / Charging |
| 对位 / 进叉 / 举升 / 载货 | Aligning / Fork entry / Lifting / Loaded |
| 灵活适配 / 快速响应 / 简单易用 / 高效协同 | Flexible Adaptation / Fast Response / Easy to Use / Efficient Collaboration |

## 听音与口播

1. 先听原速整句，再短循环难点，必要时用保调慢放，最后回原速听前后句和底乐。用时间、听到的音、期望读音、能否沿用和最小修补方式反馈。听不清时标记不确定，不凭文件名或转写猜发音。
2. 屏幕显示 **PUDU RCS V1.0**。口播按品牌认可的 PUDU 样音，R、C、S 分开读，V1.0 读 **Vee One Point Zero**。合成输入可用 `Pudu, R C S, vee one point zero. Robot Control System.`。若 Pudu 和 R 粘在一起听似 “or”，试在品牌后留短停顿，复听后再决定是否重配。
3. “thirty minutes”注意数字重音和复数尾音，作复合形容词时才按 “a thirty-minute …” 处理。听 “device disconnections” 时辨别 `dis-kuh-NEK-shunz` 中的弱读音节与重读 NEK。若听成 “dis-kac-tions”，先保留原词重读。允许改文案时，可接在前句后用 “with instant visibility into task errors and offline robots.”，同时核对原意。若脚本明确强调连接中断这一事件，保留 disconnections 的含义。
4. 未要求重配时只用所给声音对时。剪断的语尾不可假设已经补齐。用户只要试听结论时，不自动换轨。替换时保留前后辅音、呼吸和必要停顿。确认原音是纯口播还是已混音，后者不能直接叠第二层朗读。

## 本次三条试听记录

| 候选音频 | 这次的判断 | 复用边界 |
| --- | --- | --- |
| Pudu R C S Vee One Point Zero..mp3 · 2.47 秒 | 片头可用，版本号清楚，品牌与 R 略连读 | 原英文工程下一句约在 3.64 秒开始，有停顿空间。 |
| Pudu R C S, Vee One Point Zero. Robot Control System..mp3 · 4.38 秒 | 全称清楚，适合系统落版 | 工程原入声约 33.33 秒，下个卖点约 37.26 秒。剪头空白后若约 4.27 秒有声，保调 1.13 倍可留约 0.15 秒间隔。 |
| With instant visibility into task exceptions and device disconnections..mp3 · 3.90 秒 | 约 3 秒后 disconnections 中间音节不清，建议重录这一句 | 原工程约 29.64 秒进入，下一句约 33.33 秒。重录后需重新量时。 |

以上三条是试听意见。工作区 1405 帧英文合成使用原英语参考片音轨。另有后期导出，是否采用某条候选需以该文件实听为准。不能把替换建议写成已完成。

**压时计算。** 先算可用时长 = 下一句入声时间 − 本句入声时间 − 计划停顿。再用裁去多余空白后的有效时长除以可用时长，得到需要的速度倍数。若原速能放下，通常保留原速。若压缩导致吞音，先调整剪辑空隙、措辞或句界，再决定是否变速。听读感和对画面都通过后才固定。
