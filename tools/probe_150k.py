"""150000bpsでM115/M114/M503を取り、液晶混入ノイズを落として表示する。"""
import re
import time

import serial

PORT = "COM7"
BAUD = 150000
PRINTABLE = re.compile(rb"[^\x20-\x7e]")

CMDS = ("M115", "M114", "M503", "M220", "M211")


def clean(raw: bytes) -> str:
    # 液晶プロトコルの混入バイトを落として表示可能文字だけ残す
    s = PRINTABLE.sub(b"", raw).decode("ascii", "replace")
    return s.strip()


def main() -> None:
    ser = serial.Serial(PORT, BAUD, timeout=0.2)
    time.sleep(1.2)
    ser.reset_input_buffer()
    try:
        for cmd in CMDS:
            ser.write((cmd + "\n").encode())
            ser.flush()
            t0 = time.time()
            out = []
            while time.time() - t0 < 2.5:
                raw = ser.readline()
                if not raw:
                    continue
                s = clean(raw)
                if not s:
                    continue
                out.append(s)
                if s.lower().startswith("ok"):
                    break
            print(f"=== {cmd} ===")
            for line in out:
                print("  ", line)
    finally:
        ser.close()


if __name__ == "__main__":
    main()
