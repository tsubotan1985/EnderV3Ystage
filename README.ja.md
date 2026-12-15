# EnderV3Ystage

[English](README.md) | **日本語**

Ender-3 V3 SE のガントリーとツールヘッドを外し、**Y軸（奥行き）モーターとステージだけ**を
載せた1軸ステージを Windows から操作する GUI です（Tkinter、依存は pyserial のみ）。

![screenshot](docs/screenshot.png)

## このリポジトリの中身

| 場所 | 中身 |
|---|---|
| `app/` | Windows 用 GUI（`ystage/gui.py`, `robot.py`, `serial_link.py`） |
| `docs/gui.md` | GUI の操作方法（日本語） |
| `tests/` | 疑似 Marlin シリアルポートで送信ロジック・連続移動・速度反映を検証 |
| `tools/` | 立ち上げ時に使った通信プローブ・実測スクリプト |

ファームウェア側（温度センサやプローブ無しで Y 軸だけで起動する Marlin の改造）とビルド済み
`.bin` は**このリポジトリには含めていません**。アプリはそのファームと USB シリアル
（150000 bps、115200 でも可）で通信します。

## 使い方

```powershell
python -m venv .venv
.venv\Scripts\pip install -r app\requirements.txt
.venv\Scripts\python app\main.py
```

`app\run.bat` をダブルクリックしても起動します（`.venv` があればそれを使う）。

1. ポートを選び（既定 COM7）、「接続」を押す（接続時に `M115` を送信しファーム名をログに表示）
2. 移動量を選んでジョグ、速度スライダーで連続移動、N mm 移動→S 秒停止のステップ移動
3. 初回はコンソールから `M502` → `M500` を1回送って EEPROM を初期化

## 向きの決めごと

`+Y` を「手前」としています。まとめて反転したいときは `app/ystage/gui.py` の
`PLUS_Y_IS_NEAR = False` にします。

## 試験

```powershell
.venv\Scripts\python tests\test_robot_fake.py
.venv\Scripts\python tests\test_cycle_fake.py
```

どちらも `serial.Serial` を疑似プリンタに差し替えて検証し、成功すると `OK` を出します。

## ライセンス

MIT（`LICENSE` を参照）
