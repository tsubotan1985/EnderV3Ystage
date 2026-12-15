"""実機: ジョグ/連続/ステップの向きが全て一致するか、M114実測で確認する。"""
import os
import sys
import time

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "app"))

from ystage.gui import SIGN_FAR, SIGN_NEAR  # noqa: E402
from ystage.robot import Robot  # noqa: E402


def settle(robot, secs=1.4):
    time.sleep(secs)


def y(robot):
    return robot.state.y


def main():
    print(f"手前={SIGN_NEAR:+d}Y  奥={SIGN_FAR:+d}Y")
    robot = Robot(log=lambda lv, m: None)
    robot.start()
    robot.connect("COM7", 0)
    end = time.time() + 20
    while time.time() < end and not robot.state.connected:
        time.sleep(0.1)
    settle(robot, 1.5)

    robot.goto(60)
    settle(robot, 2.0)
    print(f"基準 Y={y(robot):.2f}")

    rows = []

    robot.jog(SIGN_NEAR * 5)
    settle(robot)
    rows.append(("ジョグ 手前", y(robot)))
    robot.jog(SIGN_FAR * 5)
    settle(robot)
    rows.append(("ジョグ 奥", y(robot)))

    robot.start_stream(SIGN_NEAR, 15)
    time.sleep(0.7)
    robot.stop_stream()
    robot.emergency_stop()
    settle(robot)
    rows.append(("連続 手前", y(robot)))

    robot.start_stream(SIGN_FAR, 15)
    time.sleep(0.7)
    robot.stop_stream()
    robot.emergency_stop()
    settle(robot)
    rows.append(("連続 奥", y(robot)))

    robot.start_cycle(2.0, 0.2, 2, SIGN_NEAR, 15)
    t0 = time.time()
    while time.time() - t0 < 8 and robot.state.cycle_active:
        time.sleep(0.1)
    settle(robot)
    rows.append(("ステップ 手前", y(robot)))

    robot.start_cycle(2.0, 0.2, 2, SIGN_FAR, 15)
    t0 = time.time()
    while time.time() - t0 < 8 and robot.state.cycle_active:
        time.sleep(0.1)
    settle(robot)
    rows.append(("ステップ 奥", y(robot)))

    prev = None
    for name, val in rows:
        delta = "" if prev is None else f"  ({val - prev:+.2f} mm)"
        print(f"{name:12s}: {val:8.2f}{delta}")
        prev = val

    d = {n: v for n, v in rows}
    ok = (d["ジョグ 手前"] > 60 > d["ジョグ 奥"]
          and d["連続 手前"] > d["ジョグ 奥"]
          and d["連続 奥"] < d["連続 手前"]
          and d["ステップ 手前"] > d["連続 奥"]
          and d["ステップ 奥"] < d["ステップ 手前"])
    print("RESULT:", "全一致" if ok else "不一致あり")
    robot.shutdown()
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
