"""GUIの2ペインと同じ経路でYを動かし、向きが一致するか実測する。

(a) ジョグ/絶対移動ペイン相当: robot.jog(±)
(b) 連続移動ペイン相当: robot.start_stream(±)
"""
import os
import sys
import time

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "app"))

from ystage.gui import SIGN_FAR, SIGN_NEAR  # noqa: E402
from ystage.robot import Robot  # noqa: E402


def pos(robot):
    return robot.state.y


def main():
    print(f"SIGN_NEAR={SIGN_NEAR} SIGN_FAR={SIGN_FAR}")
    robot = Robot(log=lambda lv, m: None)
    robot.start()
    robot.connect("COM7", 0)
    end = time.time() + 20
    while time.time() < end and not robot.state.connected:
        time.sleep(0.1)
    time.sleep(1.5)

    results = []
    for label, kind in (("ジョグ", "jog"), ("連続", "stream")):
        for name, sign in (("手前(近)", SIGN_NEAR), ("奥(遠)", SIGN_FAR)):
            y0 = pos(robot)
            if kind == "jog":
                robot.jog(sign * 5.0)
                time.sleep(1.2)
            else:
                robot.start_stream(sign, 20.0)
                time.sleep(0.6)
                robot.stop_stream()
                robot.emergency_stop()
                time.sleep(0.8)
            y1 = pos(robot)
            delta = y1 - y0
            results.append((label, name, delta))
            print(f"{label} {name}: {y0:.2f} → {y1:.2f}  (Δ={delta:+.2f})")
            time.sleep(0.4)

    robot.shutdown()
    # 同じ符号ラベル同士の向きが揃っているか
    d = {f"{a}_{b}": c for a, b, c in results}
    ok = (d["ジョグ_手前(近)"] * d["連続_手前(近)"] > 0) and (d["ジョグ_奥(遠)"] * d["連続_奥(遠)"] > 0)
    print("RESULT:", "一致" if ok else "不一致")


if __name__ == "__main__":
    main()
