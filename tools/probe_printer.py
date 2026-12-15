"""接続中のプリンタ(COM)から素性を吸い出す使い捨てプローブ。

使い方:  .venv/Scripts/python.exe tools/probe_printer.py COM7
読み取り専用コマンドのみ送る（M115 / M503 / M114 / M105 / M27 / M400）。動作は伴わない。
"""
import sys
import time

import serial


def try_baud(port, baud, timeout=3.0):
    print(f"=== {port} @ {baud} ===")
    try:
        ser = serial.Serial(port, baud, timeout=timeout, write_timeout=timeout)
    except Exception as exc:
        print(f"open failed: {exc}")
        return False
    try:
        time.sleep(2.0)          # ボードのリセット待ち（接続でArduinoは再起動しうる）
        ser.reset_input_buffer()
        for cmd in ("M115", "M503", "M114", "M105", "M27"):
            ser.write((cmd + "\n").encode())
            ser.flush()
            deadline = time.time() + timeout
            got = []
            while time.time() < deadline:
                line = ser.readline().decode("utf-8", "replace").strip()
                if line:
                    got.append(line)
                    if line.lower().startswith("ok"):
                        break
            print(f"--- {cmd} ---")
            for line in got:
                print("   ", line)
            if not got:
                print("    (無応答)")
        return True
    finally:
        ser.close()


def main():
    port = sys.argv[1] if len(sys.argv) > 1 else "COM7"
    for baud in (115200, 250000):
        if try_baud(port, baud):
            return


if __name__ == "__main__":
    main()
