"""実機テスト: ステップ移動 2mm → 0.5s停止 × 3回。"""
import os
import sys
import time

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "app"))

from ystage.robot import Robot  # noqa: E402


def main():
    robot = Robot(log=lambda lv, m: None)
    robot.start()
    robot.connect("COM7", 0)
    end = time.time() + 20
    while time.time() < end and not robot.state.connected:
        time.sleep(0.1)
    time.sleep(1.5)
    y0 = robot.state.y
    robot.start_cycle(step_mm=2.0, dwell_s=0.5, count=3, direction=+1, speed_mm_s=15)
    t0 = time.time()
    while time.time() - t0 < 8 and robot.state.cycle_active:
        time.sleep(0.1)
    time.sleep(0.8)
    y1 = robot.state.y
    print(f"Y {y0:.2f} → {y1:.2f} (Δ={y1 - y0:+.2f}, 期待 +6.00)")
    print(f"実行回数={robot.state.cycle_done} / active={robot.state.cycle_active}")
    ok = abs((y1 - y0) - 6.0) < 0.5 and robot.state.cycle_done == 3 and not robot.state.cycle_active
    print("RESULT:", "OK" if ok else "NG")
    robot.shutdown()
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
