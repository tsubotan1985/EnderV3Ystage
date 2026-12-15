"""生ログ観察用プローブ。何も送らずに一定時間受信し、その後M105を投げて反応を見る。"""
import sys
import time

import serial


def dump(port, baud, listen=4.0, after=8.0):
    print(f"=== {port} @ {baud} ===")
    ser = serial.Serial(port, baud, timeout=0.3)
    try:
        t0 = time.time()
        print("--- 無送信で受信 ---")
        while time.time() - t0 < listen:
            raw = ser.readline()
            if raw:
                print(f"{time.time()-t0:6.2f}s  {raw!r}")
        print("--- M105 x1 送信 ---")
        ser.write(b"M105\n")
        ser.flush()
        t0 = time.time()
        while time.time() - t0 < after:
            raw = ser.readline()
            if raw:
                print(f"{time.time()-t0:6.2f}s  {raw!r}")
        print("--- 改行のみ x3 ---")
        for _ in range(3):
            ser.write(b"\n")
            ser.flush()
            time.sleep(0.4)
        t0 = time.time()
        while time.time() - t0 < 3.0:
            raw = ser.readline()
            if raw:
                print(f"{time.time()-t0:6.2f}s  {raw!r}")
    finally:
        ser.close()


if __name__ == "__main__":
    port = sys.argv[1] if len(sys.argv) > 1 else "COM7"
    for baud in (115200, 250000):
        try:
            dump(port, baud)
        except Exception as exc:
            print(f"{baud}: {exc}")
