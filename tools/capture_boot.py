"""起動ログの取得（読み取り専用）。電源を入れる前から開いておき、生データを表示する。

使い方: .venv/Scripts/python.exe tools/capture_boot.py COM7 25
"""
import sys
import time

import serial


def main() -> None:
    port = sys.argv[1] if len(sys.argv) > 1 else "COM7"
    secs = float(sys.argv[2]) if len(sys.argv) > 2 else 25.0
    ser = serial.Serial(port, 115200, timeout=0.2)
    print(f"--- {port} を開きました。いま電源を入れてください（{secs:.0f}秒間読みます）---")
    t0 = time.time()
    seen = 0
    try:
        while time.time() - t0 < secs:
            raw = ser.readline()
            if raw:
                seen += 1
                print(f"{time.time()-t0:6.2f}s  {raw!r}")
            else:
                time.sleep(0.05)
    finally:
        ser.close()
    print(f"--- 受信 {seen} 行 ---")
    if seen == 0:
        print("無出力: MCUがアプリを動かしていない（ブートローダ停止/ハングの可能性）")


if __name__ == "__main__":
    main()
