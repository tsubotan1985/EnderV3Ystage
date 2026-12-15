"""ステップ移動の周期を実測: 50mm@25mm/s(約2秒) + 停止1.0秒 × 2回 → 期待 約6秒。"""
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
    robot.goto(20)
    # 移動完了まで待つ（既定速度10mm/sだと長い）
    t_wait = time.time()
    while time.time() - t_wait < 40 and (robot.state.moving or abs(robot.state.y - 20) > 0.5):
        time.sleep(0.2)
    time.sleep(0.5)
    print(f"開始位置 Y={robot.state.y:.2f}")

    t0 = time.time()
    robot.start_cycle(step_mm=50.0, dwell_s=1.0, count=2, direction=+1, speed_mm_s=25)
    while time.time() - t0 < 30 and robot.state.cycle_active:
        time.sleep(0.05)
    elapsed = time.time() - t0
    print(f"2回の所要時間: {elapsed:.2f} s （移動 50mm@25mm/s ×2 = 約4s + 停止1s ×2 = 約6s 期待）")
    print(f"最終Y={robot.state.y:.2f}  done={robot.state.cycle_done}")
    ok = elapsed > 5.5
    print("RESULT:", "停止時間は移動後に確保されている" if ok else "停止が移動時間に食い込んでいる")
    robot.shutdown()
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
