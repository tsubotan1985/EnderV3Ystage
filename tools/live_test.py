"""実機テスト: 接続→位置取得→Yを±2mm→位置確認。動くのはYだけ（2mm）。"""
import os
import sys
import time

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "app"))

from ystage.robot import Robot  # noqa: E402

logs = []


def log(level, msg):
    logs.append(f"{level}:{msg}")
    print(f"  [{level}] {msg}")


def wait_idle(robot, secs=8.0):
    end = time.time() + secs
    while time.time() < end:
        if not robot.state.moving:
            return True
        time.sleep(0.05)
    return False


def main():
    robot = Robot(log=log)
    robot.start()
    robot.connect("COM7", 0)           # 0 = 自動判定
    end = time.time() + 20
    while time.time() < end and not robot.state.connected:
        time.sleep(0.1)
    print("connected:", robot.state.connected, " y=", robot.state.y)
    if not robot.state.connected:
        return 1

    # 最初の位置テレメトリが来るまで待つ
    end = time.time() + 6
    while time.time() < end and robot.state.y == 0.0:
        time.sleep(0.1)

    y0 = robot.state.y
    robot.jog(+2.0)
    wait_idle(robot)
    time.sleep(0.6)
    y1 = robot.state.y
    robot.jog(-2.0)
    wait_idle(robot)
    time.sleep(0.6)
    y2 = robot.state.y
    print(f"Y: {y0:.2f} → {y1:.2f} → {y2:.2f}")
    ok = abs(y1 - y0) > 1.0 and abs(y2 - y0) < 1.0
    print("RESULT:", "OK" if ok else "NG")
    robot.shutdown()
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
