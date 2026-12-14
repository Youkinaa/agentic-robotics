# 实验 1 的代码

页面：[实验 1　评分器和执行记录](../../docs/simulation/experiment-01.md)。

## 实时观察叠积木

在已安装实验依赖的 Python 环境中，进入 `experiments/01`，运行以下命令。

```bash
python run_with_record.py 1 --visual
```

也可以在 VS Code 的「运行和调试」中选择「实验 01 · 实时三维可视化」。使用带图形桌面的环境，macOS 上请用 `mjpython` 启动。省略 `--visual` 时照常运行，无需打开窗口。

窗口先显示种子 1 对应的初始布局。点击窗口后用键盘控制，鼠标左键拖动可旋转视角，滚轮可缩放。

| 按键 | 操作 |
| --- | --- |
| 空格 | 开始、暂停或继续 |
| N | 执行到当前动作结束后暂停。停在两个动作之间时执行下一条动作 |
| R | 恢复相同种子的初始布局并暂停 |
| Esc | 退出，也可以直接关闭窗口 |

加上 `--speed 0.5` 可用半速观察。倍速范围为 0.1 到 5，只影响播放节奏。初始夹爪已张开，第一条 `open` 会推进 0.6 秒仿真时间，夹爪可能看不出明显变化。

两种模式共用 [run_with_record.py](run_with_record.py) 的动作列表。`robot.after_step` 在每个物理步通知 [viewer.py](../tools/viewer.py)，窗口直接显示当前仿真状态。旧命令 `python run_visual.py 1` 也会进入同一流程。

可视化模式完成一轮后，窗口停留在最终画面。`out/seed-1/` 下的 `record.jsonl`、`run.json` 和 `final_state.npy` 会更新。中途重置或退出会丢弃本轮未完成的记录，保留上轮完整结果。已有的 GIF 和截图需要另外重新生成。
