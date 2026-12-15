"""ボーレート総当たりでM115の応答を探す（読み取りのみ＋M115送信）。"""
import time

import serial

BAUDS = (115200, 250000, 150000, 128000, 230400, 921600, 57600, 38400)


def probe(port: str) -> None:
    for baud in BAUDS:
        try:
            ser = serial.Serial(port, baud, timeout=0.2)
        except Exception as exc:                              # noqa: BLE001
            print(f"{baud}: open失敗 {exc}")
            continue
        try:
            time.sleep(1.0)
            ser.reset_input_buffer()
            ser.write(b"M115\n")
            ser.flush()
            t0 = time.time()
            got = []
            while time.time() - t0 < 1.8:
                raw = ser.readline()
                if raw:
                    got.append(raw)
            print(f"{baud:7d}: {len(got)} 行  {got[:2]}")
        finally:
            ser.close()


if __name__ == "__main__":
    probe("COM7")
