"""移動そのものの所要時間を測る（G1→M400の実測）。"""
import re
import time

import serial

PORT, BAUD = "COM7", 150000
STRIP = re.compile(rb"[^\x20-\x7e]")


def send(ser, cmd, timeout=30.0):
    ser.write((cmd + "\n").encode())
    ser.flush()
    t0 = time.time()
    while time.time() - t0 < timeout:
        raw = ser.readline()
        if not raw:
            continue
        s = STRIP.sub(b"", raw).decode("ascii", "replace").strip()
        if s.lower().startswith("ok"):
            return time.time() - t0
    return None


def main():
    ser = serial.Serial(PORT, BAUD, timeout=0.2)
    time.sleep(1.2)
    ser.reset_input_buffer()
    try:
        send(ser, "G90")
        send(ser, "M400")
        for dist, speed in ((50, 25), (50, 25), (10, 25), (50, 100)):
            ser.write((f"G91\n").encode())
            ser.flush(); time.sleep(0.05)
            dt = send(ser, f"G1 Y{dist} F{speed * 60}")
            wait = send(ser, "M400", timeout=60)
            print(f"{dist}mm @ {speed}mm/s : G1応答 {dt:.3f}s / M400待ち {wait:.3f}s (理論 {dist/speed:.2f}s)")
            send(ser, "G90")
            time.sleep(0.3)
    finally:
        ser.close()


if __name__ == "__main__":
    main()
