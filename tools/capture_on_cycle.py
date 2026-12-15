"""電源サイクルを検出して起動ログを取る（読み取り専用）。

ポートが消える→再び現れるのを待ち、出現直後から一定時間読む。
使い方: .venv/Scripts/python.exe tools/capture_on_cycle.py COM7 180 90
"""
import sys
import time

import serial
import serial.tools.list_ports


def present(port: str) -> bool:
    return any(p.device == port for p in serial.tools.list_ports.comports())


def main() -> None:
    port = sys.argv[1] if len(sys.argv) > 1 else "COM7"
    wait_s = float(sys.argv[2]) if len(sys.argv) > 2 else 180.0
    read_s = float(sys.argv[3]) if len(sys.argv) > 3 else 90.0

    print(f"{port}: いったん消える（電源OFF）のを待ちます…", flush=True)
    end = time.time() + wait_s
    saw_absent = None
    if not present(port):
        saw_absent = time.time()
    while time.time() < end:
        if not present(port):
            saw_absent = time.time()
            print("電源OFFを検出。ONを待ちます…", flush=True)
            break
        time.sleep(0.3)
    if saw_absent is None:
        print("電源OFFを検出できませんでした（切らずにONのまま？）")
        return

    # 出現待ち
    while time.time() < end:
        if present(port):
            break
        time.sleep(0.2)
    else:
        print("ポートが再出現しませんでした")
        return

    print("ポート出現。即読み取り開始", flush=True)
    ser = None
    for _ in range(6):
        try:
            ser = serial.Serial(port, 115200, timeout=0.2)
            break
        except Exception:                                     # noqa: BLE001
            time.sleep(0.5)
    if ser is None:
        print("open失敗")
        return

    t0 = time.time()
    seen = 0
    try:
        while time.time() - t0 < read_s:
            try:
                raw = ser.readline()
            except Exception as exc:                          # noqa: BLE001
                print("読み取り中断:", exc, flush=True)
                try:
                    ser.close()
                    time.sleep(1.0)
                    ser = serial.Serial(port, 115200, timeout=0.2)
                except Exception:                             # noqa: BLE001
                    break
                continue
            if raw:
                seen += 1
                print(f"{time.time()-t0:6.2f}s  {raw!r}", flush=True)
            else:
                time.sleep(0.05)
    finally:
        try:
            ser.close()
        except Exception:                                     # noqa: BLE001
            pass
    print(f"--- 受信 {seen} 行 ---")


if __name__ == "__main__":
    main()
