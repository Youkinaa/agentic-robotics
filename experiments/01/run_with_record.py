"""实验 1：按事先写好的动作，把红色积木叠到绿色积木上，并留下执行记录。

用法：python run_with_record.py 3 [--visual] [--speed 0.5]
"""
import argparse
import json
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))   # 共用的代码在上一级目录

from record import Record
from robots.so101 import connect
from tasks import stack

TRAVEL, GRASP, PLACE, CLEAR = 0.060, 0.012, 0.046, 0.075   # 夹爪的四个高度，单位是米


def execute(world, out, viewer):
    robot = connect(world)
    seed = world.seed

    # 观察：直接读取仿真环境里积木的真实位置
    red, green = world.block("red"), world.block("green")

    # 决定：动作是事先写好的，两种模式使用相同的指令
    steps = [
        ("set_gripper", "open"),
        ("move_gripper", red.x, red.y, TRAVEL, red.yaw),
        ("move_gripper", red.x, red.y, GRASP, red.yaw),
        ("set_gripper", "close"),
        ("move_gripper", red.x, red.y, TRAVEL),
        ("move_gripper", green.x, green.y, TRAVEL),
        ("move_gripper", green.x, green.y, PLACE),
        ("set_gripper", "open"),
        ("move_gripper", green.x, green.y, CLEAR),
        ("rest",),
    ]

    # 行动：逐个执行并记录。查看器只接收动作信息和仿真步进通知。
    if viewer:
        robot.after_step = viewer.after_step
        print("初始积木坐标（米）", world.blocks())
    record = Record(out / "record.jsonl", robot.now, robot="so101", task="stack", seed=seed)
    with record.file:
        for index, (action, *arguments) in enumerate(steps, 1):
            if viewer:
                viewer.before_action(index, len(steps), action, arguments)
            returned = getattr(robot, action)(*arguments)
            record.add("action", name=action, arguments=arguments, returned=returned,
                       observation=robot.observe(), blocks=world.blocks())
            if viewer:
                print(f"     {robot.now():.3f}s  返回值 {returned}", flush=True)

    # 把仿真环境最后的状态存下来，供评分器读取
    (out / "run.json").write_text(json.dumps({"robot": "so101", "task": "stack", "seed": seed}))
    world.save(out / "final_state.npy")


def run(world, viewer=None):
    out = HERE / "out" / f"seed-{world.seed}"
    out.mkdir(parents=True, exist_ok=True)
    if viewer:
        # 完成整轮后才替换结果，避免重置或提前关窗时留下半份记录。
        with TemporaryDirectory(dir=out) as temp:
            execute(world, Path(temp), viewer)
            for name in ("record.jsonl", "run.json", "final_state.npy"):
                (Path(temp) / name).replace(out / name)
        print("最终积木坐标（米）", world.blocks())
    else:
        execute(world, out, None)
    print("完成")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("seed", type=int, nargs="?", default=1)
    parser.add_argument("--visual", action="store_true", help="在 MuJoCo 窗口中实时观察动作")
    parser.add_argument("--speed", type=float, help="可视化播放倍速，默认 1")
    args = parser.parse_args(argv)
    if args.speed is not None and (not args.visual or not 0.1 <= args.speed <= 5):
        parser.error("--speed 需配合 --visual 使用，范围为 0.1 到 5")

    world = stack.World(args.seed)
    if args.visual:
        from tools.viewer import run_with_viewer

        run_with_viewer(world, run, speed=args.speed or 1.0)
    else:
        run(world)


if __name__ == "__main__":
    main()
