"""生ログ付きの最小確認: 接続→M114→ジョグ+5→M114→ジョグ-5→M114。"""
import os
import sys
import time

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "app"))

from ystage.robot import Robot  # noqa: E402


def main():
    robot = Robot(log=lambda lv, m: print(f"  [{lv}] {m}") if lv in ("tx", "rx", "warn", "error") else None)
    robot.start()
    robot.connect("COM7", 0)
    end = time.time() + 20
    while time.time() < end and not robot.state.connected:
        time.sleep(0.1)
    time.sleep(1.5)
    print("--- 初期位置 ---")
    robot.send("M400\nM114")
    time.sleep(1.5)
    print("state.y =", robot.state.y)

    print("--- ジョグ +5 ---")
    robot.jog(+5)
    time.sleep(2.0)
    print("state.y =", robot.state.y)

    print("--- ジョグ -5 ---")
    robot.jog(-5)
    time.sleep(2.0)
    print("state.y =", robot.state.y)
    robot.shutdown()


if __name__ == "__main__":
    main()
