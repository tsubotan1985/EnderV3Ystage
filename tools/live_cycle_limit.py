"""実機: ステップ移動がアプリ内リミットでクランプされ、端で止まるか。

リミット10〜20mm、7mm×5回 → 10→17→20(クランプ) で終了するはず。
"""
import os
import sys
import time

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "app"))

from ystage.robot import Robot  # noqa: E402


def main():
    logs = []
    robot = Robot(log=lambda lv, m: logs.append(f"{lv}:{m}") if lv in ("warn",) else None)
    robot.start()
    robot.connect("COM7", 0)
    end = time.time() + 20
    while time.time() < end and not robot.state.connected:
        time.sleep(0.1)
    time.sleep(1.2)

    robot.set_limits(10, 20)
    robot.update_speed(25)
    robot.goto(10)
    t = time.time()
    while time.time() - t < 30 and abs(robot.state.y - 10) > 0.3:
        time.sleep(0.1)
    print(f"開始 Y={robot.state.y:.2f}（リミット10〜20）")

    t0 = time.time()
    robot.start_cycle(step_mm=7.0, dwell_s=0.3, count=5, direction=+1, speed_mm_s=25)
    while time.time() - t0 < 30 and robot.state.cycle_active:
        time.sleep(0.05)
    time.sleep(0.8)
    print(f"実行回数={robot.state.cycle_done} 最終Y={robot.state.y:.2f}（期待 1回 / 17.00）")
    print("警告:", logs)
    ok = robot.state.cycle_done == 1 and abs(robot.state.y - 17) < 0.3
    print("RESULT:", "OK（超える回は実行せず停止）" if ok else "NG")
    robot.shutdown()
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
