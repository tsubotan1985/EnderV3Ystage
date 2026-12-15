"""ポートの出現を待ってから起動ログを取る（読み取り専用）。

使い方: .venv/Scripts/python.exe tools/capture_boot_wait.py COM7 90 40
        （ポート出現を最大90秒待ち、出現後40秒読む）
"""
import sys
import time

import serial
import serial.tools.list_ports


def wait_port(port: str, timeout: float) -> bool:
    end = time.time() + timeout
    while time.time() < end:
        if any(p.device == port for p in serial.tools.list_ports.comports()):
            return True
        time.sleep(0.5)
    return False


def main() -> None:
    port = sys.argv[1] if len(sys.argv) > 1 else "COM7"
    wait_s = float(sys.argv[2]) if len(sys.argv) > 2 else 90.0
    read_s = float(sys.argv[3]) if len(sys.argv) > 3 else 40.0
    print(f"{port} の出現を最大{wait_s:.0f}秒待ちます…")
    if not wait_port(port, wait_s):
        print("ポートが出ませんでした（電源OFF/USB未接続/ドライバ）")
        return
    print("ポート出現。開きます…")
    ser = None
    for attempt in range(5):
        try:
            ser = serial.Serial(port, 115200, timeout=0.2)
            break
        except Exception as exc:                              # noqa: BLE001
            print(f"open失敗({attempt}):", exc)
            time.sleep(1.0)
    if ser is None:
        return
    print(f"--- {read_s:.0f}秒間、受信した生データを表示 ---")
    t0 = time.time()
    seen = 0
    try:
        while time.time() - t0 < read_s:
            try:
                raw = ser.readline()
            except Exception as exc:                          # noqa: BLE001
                print("読み取り中断（再オープン）:", exc, flush=True)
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
        ser.close()
    print(f"--- 受信 {seen} 行 ---")
    if seen == 0:
        print("無出力: MCUがアプリを動かしていない可能性（ブートローダ停止/ハング）")


if __name__ == "__main__":
    main()
