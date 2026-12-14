"""用同一份 MuJoCo 状态实时显示实验。动作选择和执行由实验脚本负责。"""
import time
from queue import SimpleQueue

import glfw
import mujoco
import mujoco.viewer


class _Reset(Exception):
    """中断当前动作，重新开始这一轮。"""


class _Quit(Exception):
    """关闭窗口或按 Esc 时退出。"""


class Viewer:
    def __init__(self, window, data, keys, speed):
        self.window = window
        self.data = data
        self.keys = keys
        self.speed = speed
        self.mode = "Paused"
        self.label = "Initial layout"
        self.start = time.monotonic()
        self.next_frame = 0.0

    def _refresh(self):
        text = (
            f"{self.mode}   {self.label}\n"
            f"Time {self.data.time:.2f} s    Speed {self.speed:g}x\n"
            "Space: play/pause   N: next   R: reset   Esc: exit"
        )
        self.window.set_texts((mujoco.mjtFont.mjFONT_NORMAL, None, text, None))
        self.window.sync()

    def _controls(self):
        # 窗口线程只负责把按键放入队列，仿真线程在这里处理。
        while self.window.is_running():
            while not self.keys.empty():
                key = self.keys.get()
                if key == glfw.KEY_ESCAPE:
                    raise _Quit
                if key == glfw.KEY_R:
                    raise _Reset
                if self.mode == "Finished":
                    continue
                if key == glfw.KEY_SPACE:
                    self.mode = "Running" if self.mode == "Paused" else "Paused"
                elif key == glfw.KEY_N:
                    self.mode = "Single"
                else:
                    continue
                # 恢复播放时排除暂停耗时，避免突然快进。
                self.start = time.monotonic() - self.data.time / self.speed
            if self.mode in ("Running", "Single"):
                return
            self._refresh()
            time.sleep(1 / 30)
        raise _Quit

    def before_action(self, index, total, action, arguments):
        """单步执行时停在上一条指令结束的状态。"""
        if self.mode == "Single":
            self.mode = "Paused"
        self._controls()
        args = ", ".join(str(round(x, 4)) if isinstance(x, float) else str(x)
                         for x in arguments)
        self.label = f"{index}/{total}   {action}({args})"
        print(f"[{index:02d}] {self.data.time:.3f}s  {action}{tuple(arguments)}", flush=True)
        self._refresh()

    def after_step(self):
        """每个物理步检查输入，运动中按约 60 帧每秒刷新。"""
        self._controls()
        now = time.monotonic()
        if now >= self.next_frame:
            self._refresh()
            self.next_frame = now + 1 / 60
        target = self.start + self.data.time / self.speed
        time.sleep(max(0, target - time.monotonic()))

    def finish(self):
        self.mode = "Finished"
        self._controls()


def run_with_viewer(world, run, speed=1.0):
    """调用 run(world, viewer)。重置时恢复初始物理状态，再次调用实验。"""
    initial = mujoco.MjData(world.model)
    mujoco.mj_copyData(initial, world.model, world.data)
    keys = SimpleQueue()
    print("点击 MuJoCo 窗口，空格播放或暂停，N 执行一个动作，R 重置，Esc 退出。")
    with mujoco.viewer.launch_passive(
        world.model, world.data, key_callback=keys.put,
        show_left_ui=False, show_right_ui=False,
    ) as window:
        camera, option = world.view()
        with window.lock():
            window.cam.lookat[:] = camera.lookat
            window.cam.distance = camera.distance
            window.cam.azimuth = camera.azimuth
            window.cam.elevation = camera.elevation
            window.opt.geomgroup[:] = option.geomgroup
        while window.is_running():
            viewer = Viewer(window, world.data, keys, speed)
            try:
                run(world, viewer)
                viewer.finish()
            except _Reset:
                mujoco.mj_copyData(world.data, world.model, initial)
            except _Quit:
                break
