"""実機テスト第2段: 連続移動（速度変更）→停止。"""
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
    if not robot.state.connected:
        print("接続失敗")
        return 1
    end = time.time() + 6
    while time.time() < end and robot.state.y == 0.0:
        time.sleep(0.1)

    y0 = robot.state.y
    robot.update_speed(20)
    robot.start_stream(+1, 20)
    time.sleep(1.0)
    y1 = robot.state.y
    robot.update_speed(40)
    time.sleep(1.0)
    y2 = robot.state.y
    robot.stop_stream()
    robot.emergency_stop()
    time.sleep(1.0)
    y3 = robot.state.y
    print(f"Y: start={y0:.2f} 1s@20mm/s={y1:.2f} +1s@40mm/s={y2:.2f} stop={y3:.2f}")
    d1, d2 = y1 - y0, y2 - y1
    print(f"移動量: 前半 {d1:.2f} mm / 後半 {d2:.2f} mm")
    ok = d1 > 5 and d2 > d1 * 1.3
    print("RESULT:", "OK（速度変更が効いている）" if ok else "要確認")
    robot.shutdown()
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
