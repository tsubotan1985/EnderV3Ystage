"""連続移動の向きだけを、十分な待ち時間で実測する。"""
import os
import sys
import time

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "app"))

from ystage.gui import SIGN_FAR, SIGN_NEAR  # noqa: E402
from ystage.robot import Robot  # noqa: E402


def main():
    robot = Robot(log=lambda lv, m: None)
    robot.start()
    robot.connect("COM7", 0)
    end = time.time() + 20
    while time.time() < end and not robot.state.connected:
        time.sleep(0.1)

    def wait_idle():
        time.sleep(2.5)

    robot.goto(60)
    t_wait = time.time()
    while time.time() - t_wait < 40 and abs(robot.state.y - 60) > 0.5:
        time.sleep(0.2)
    time.sleep(0.5)
    print(f"基準 Y={robot.state.y:.2f}")

    robot.start_stream(SIGN_NEAR, 15)
    time.sleep(0.6)
    robot.stop_stream()
    robot.emergency_stop()
    wait_idle()
    yn = robot.state.y
    print(f"連続 手前: {yn:.2f}")

    robot.start_stream(SIGN_FAR, 15)
    time.sleep(0.6)
    robot.stop_stream()
    robot.emergency_stop()
    wait_idle()
    yf = robot.state.y
    print(f"連続 奥  : {yf:.2f}")

    ok = yn > 60.0 and yf < yn
    print("RESULT:", "手前=+Y / 奥=-Y で一致" if ok else "不一致")
    robot.shutdown()
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
