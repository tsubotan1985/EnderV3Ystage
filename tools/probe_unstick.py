"""キューの詰まりを解く試行。M108(待機解除)→M410(緊急停止)→M115 の順で確認。"""
import sys
import time

import serial


def probe(port, baud=115200):
    ser = serial.Serial(port, baud, timeout=0.5)
    try:
        for cmd, wait in (("M108", 3.0), ("M410", 3.0), ("M115", 5.0)):
            print(f"--- send {cmd} ---")
            ser.write((cmd + "\n").encode())
            ser.flush()
            t0 = time.time()
            while time.time() - t0 < wait:
                line = ser.readline().decode("utf-8", "replace").strip()
                if line:
                    print(f"{time.time()-t0:5.2f}s  {line}")
    finally:
        ser.close()


if __name__ == "__main__":
    probe(sys.argv[1] if len(sys.argv) > 1 else "COM7")
