"""M115とM211を繰り返し送って、機種名とソフトリミットを確実に取る。"""
import re
import time

import serial

PORT, BAUD = "COM7", 150000
STRIP = re.compile(rb"[^\x20-\x7e]")


def ask(ser, cmd, secs=2.0):
    ser.write((cmd + "\n").encode())
    ser.flush()
    t0, out = time.time(), []
    while time.time() - t0 < secs:
        raw = ser.readline()
        if not raw:
            continue
        s = STRIP.sub(b"", raw).decode("ascii", "replace").strip()
        if not s:
            continue
        out.append(s)
        if s.lower().startswith("ok"):
            break
    return out


def main():
    ser = serial.Serial(PORT, BAUD, timeout=0.2)
    time.sleep(1.2)
    ser.reset_input_buffer()
    try:
        for _ in range(6):
            lines = ask(ser, "M115", 2.0)
            hit = [l for l in lines if "FIRMWARE_NAME" in l or "MACHINE_TYPE" in l]
            if hit:
                for l in hit:
                    print("M115>>", l)
                break
        for _ in range(3):
            lines = ask(ser, "M211", 2.0)
            hit = [l for l in lines if "Soft endstops" in l or "Min" in l]
            if hit:
                for l in hit:
                    print("M211>>", l)
                break
        print("M114>>", ask(ser, "M114", 1.5))
    finally:
        ser.close()


if __name__ == "__main__":
    main()
