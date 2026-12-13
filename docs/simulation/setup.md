# 实验准备与运行说明

[返回随章实验总览](./index.md)

## 环境配置与验证

实验需要 Python 3.12，以下命令已在 macOS 和 Linux 上验证通过（Windows 尚未实测），下载机械臂模型需联网访问 GitHub。从仓库根目录出发，进入 `experiments` 目录，创建虚拟环境、安装依赖并下载模型：

```bash
cd experiments
python3.12 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python robots/so101/fetch_model.py
```

最后一条命令下载完成后，终端会打印：

```
模型文件已就绪，共 25 个
```

在同一个 `experiments` 目录下继续运行两条命令，跑完一次叠积木（参数 `1` 为布局种子编号）并导出结束时的桌面截图（在没有显示器的 Linux 机器上，运行截图或动画命令前须先执行 `export MUJOCO_GL=egl`，改用离屏渲染）：

```bash
.venv/bin/python 01/run.py 1
.venv/bin/python tools/picture.py 01/out/seed-1
```

终端依次打印 `完成` 和 `01/out/seed-1/final.png`。打开生成的图片，看到红色积木叠在绿色积木上（图 1），即说明仿真环境与截图功能已经就绪，可以直接开始[实验 1](./experiment-01.md)。

<p align="center"><img src="./figs/index/smoke-seed-1.png" alt="机械臂松开夹爪，红色积木叠在绿色积木上" width="520" style="width:520px"></p>

图 1 种子 1 的回合结束画面，可与本机生成的 `01/out/seed-1/final.png` 对照。

补充说明：

- 如果本机没有安装 Python 3.12，可用 [uv](https://docs.astral.sh/uv/) 替代上面创建环境与安装依赖的两步，自动下载独立的 Python 3.12 并创建同样的 `.venv` 目录：`uv venv --python 3.12 && uv pip install -r requirements.txt`，后续命令保持不变。
- 实验 3 起如需向真实大模型发起请求，按[实验 3 第二步](./experiment-03.md#live-model)的说明配置 `providers.json` 和 `.env` 中的密钥即可。不配置密钥时，按各实验页给出的重放命令使用预录记录即可走完全程，例如在 `experiments/03/` 下运行 `python run.py 2 replay`，程序会读取预录的大模型决定并在本机仿真中执行。

## 代码组织

[`experiments/`](https://github.com/datawhalechina/agentic-robotics/tree/main/experiments) 目录分两层组织：各实验目录（`01/`–`07/`）存放本实验新讲的 Harness 代码（前五个实验为便于通读的精简版，实验 6 和实验 7 与完整版一致），以及对应的运行脚本、分析工具和预录记录。完整版 Harness 放在 `harness/` 里，供后续实验直接调用。

| 路径 | 说明 |
|---|---|
| [`01/`](https://github.com/datawhalechina/agentic-robotics/tree/main/experiments/01)–[`07/`](https://github.com/datawhalechina/agentic-robotics/tree/main/experiments/07) | 各实验的独立目录，包含本实验新讲的 Harness 代码、运行与分析脚本及预录记录 |
| [`run.py`](https://github.com/datawhalechina/agentic-robotics/blob/main/experiments/run.py) | 通用运行脚本，按名称加载机器人和任务（实验 6 第四步直接调用，实验 7 由 [`07/run.py`](https://github.com/datawhalechina/agentic-robotics/blob/main/experiments/07/run.py) 封装调用） |
| [`harness/`](https://github.com/datawhalechina/agentic-robotics/tree/main/experiments/harness) | 完整版 Harness，汇聚前面各实验的代码供后续实验调用 |
| [`skills/`](https://github.com/datawhalechina/agentic-robotics/tree/main/experiments/skills) | 共用技能库，每条技能一个子目录，实验 7 起使用 |
| [`robots/`](https://github.com/datawhalechina/agentic-robotics/tree/main/experiments/robots) | [SO-101](https://github.com/datawhalechina/agentic-robotics/tree/main/experiments/robots/so101) 的动作与观测接口、工具、门控前提和下层控制程序 |
| [`tasks/`](https://github.com/datawhalechina/agentic-robotics/tree/main/experiments/tasks) | 任务定义与代码编排流程，包含叠积木、传送带抓取和不同高度的积木叠放 |
| [`grader/`](https://github.com/datawhalechina/agentic-robotics/tree/main/experiments/grader) | 独立运行的评分器 |
| [`tools/`](https://github.com/datawhalechina/agentic-robotics/tree/main/experiments/tools) | 截图、重放动画、技能入库检查等辅助脚本 |
| [`dev/`](https://github.com/datawhalechina/agentic-robotics/tree/main/experiments/dev) | 核对页面命令、代码切片、输出与图片是否一致的检查脚本 |
| `models/` | 下载的机械臂模型文件（本地生成，不进入仓库） |
| [`providers.json`](https://github.com/datawhalechina/agentic-robotics/blob/main/experiments/providers.json)、[`.env.example`](https://github.com/datawhalechina/agentic-robotics/blob/main/experiments/.env.example) | 大模型服务配置与密钥文件模板，实验 3 起使用 |

## 运行环境、重放与校验说明

### 已验证平台

实验 1 到实验 7 各页命令块中展示的输出，已在以下两种环境中核对一致（Windows 尚未实测）：

| 系统 | Python | 主要依赖 |
|---|---|---|
| macOS 26（arm64） | 3.12.13 | mujoco 3.8.1、numpy 2.5.5、pillow 12.3.0 |
| Ubuntu 22.04（x86_64，无显示器） | 3.12.16 | 同上 |

### 重放与跨平台差异

前两个实验不调用大模型，实验 3 到实验 7 中只有涉及大模型决策的步骤才会接入模型，其余步骤由代码驱动。由于大模型每次回复可能不同，这些步骤在页面里展示了预录的执行记录，重放时不发起真实请求，本机仿真与门控的输出在上述两种环境中一致。

部分回合中夹指推开积木或发生碰撞后的轨迹对浮点计算较为敏感，在不同平台上可能略有出入。遇到这类回合时，实验命令会直接读取预录记录，或给出跨平台提示并将批量对照收进对应实验的数据附录。

### 一致性校验与模型来源

修改代码或实验页后，可在 `experiments` 目录下运行 `.venv/bin/python dev/check.py` 核对全部实验，或在末尾加上实验编号（如 `03`）只核对单个实验。脚本会自动核对各实验页与数据附录的命令输出、Python 代码块来源、图片体积，以及前五个实验与 `harness/` 的代码一致性（输出按顺序匹配页面保留行，支持 `……` 省略）。脚本不检查需要 API 密钥的命令，也不检查本页和实验总览。校验实验 7 时会先运行 `07/reset.py`，清空 `07/copy/` 练习副本和技能库的验证记录。

SO-101 模型取自 [MuJoCo Menagerie](https://github.com/google-deepmind/mujoco_menagerie) 的 `robotstudio_so101` 目录，采用 Apache-2.0 许可，详见[固定版本和文件校验清单](https://github.com/datawhalechina/agentic-robotics/blob/main/experiments/robots/so101/model-source.json)。
