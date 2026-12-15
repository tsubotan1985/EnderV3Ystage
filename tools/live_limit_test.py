"""実機: アプリ内リミットがジョグ/絶対移動にも効くか確認（10〜20mmに制限して超過を指示）。"""
import os
import sys
import time

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "app"))

from ystage.robot import Robot  # noqa: E402


def main():
    logs = []
    robot = Robot(log=lambda lv, m: logs.append(f"{lv}:{m}") if lv in ("warn", "error") else None)
    robot.start()
    robot.connect("COM7", 0)
    end = time.time() + 20
    while time.time() < end and not robot.state.connected:
        time.sleep(0.1)
    time.sleep(1.5)

    robot.set_limits(10, 20)
    robot.goto(15)
    time.sleep(2.0)
    print(f"goto(15) → Y={robot.state.y:.2f}")

    robot.jog(+100)          # 上限20でクランプされるはず
    time.sleep(2.5)
    y_after_jog = robot.state.y
    print(f"jog(+100) → Y={y_after_jog:.2f}（期待 20.00）")

    robot.goto(200)          # 上限20でクランプ
    time.sleep(2.0)
    y_after_goto = robot.state.y
    print(f"goto(200) → Y={y_after_goto:.2f}（期待 20.00）")

    robot.goto(0)            # 下限10でクランプ
    time.sleep(2.0)
    y_after_low = robot.state.y
    print(f"goto(0)  → Y={y_after_low:.2f}（期待 10.00）")

    print("警告ログ:", [l for l in logs if "制限" in l])
    ok = abs(y_after_jog - 20) < 0.3 and abs(y_after_goto - 20) < 0.3 and abs(y_after_low - 10) < 0.3
    print("RESULT:", "OK" if ok else "NG")
    robot.shutdown()
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
