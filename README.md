# EnderV3Ystage

**English** | [日本語](README.ja.md)

Windows GUI (Tkinter) for driving a Creality Ender-3 V3 SE that has been converted into a
single-axis (Y) depth stage: the gantry and toolhead are removed and only the Y motor,
stage and stock LCD remain.

![screenshot](docs/screenshot.png)

## What is in this repository

| Path | Contents |
|---|---|
| `app/` | Windows GUI (`app/ystage/gui.py`, `robot.py`, `serial_link.py`). Only dependency is `pyserial` |
| `docs/gui.md` | GUI operation guide (Japanese) |
| `tests/` | Sends G-code against a fake Marlin serial port and checks the ordering streaming logic |
| `tools/` | Small probe/measurement scripts used while bringing the machine up |

The firmware side (a Marlin patch that boots Y-only without thermistors or the probe) and
the prebuilt `.bin` are **not** published here. The app talks to that firmware over USB
serial at 150000 bps (115200 also works).

## Install and run

```powershell
python -m venv .venv
.venv\Scripts\pip install -r app\requirements.txt
.venv\Scripts\python app\main.py
```

or double-click `app\run.bat` (it uses `.venv` if present).

1. Pick the serial port (COM7 by default), press **接続** (Connect). The app sends `M115`
   on connect and logs the firmware name.
2. Jog with the buttons/keys, choose a step size, set the speed slider for continuous
   motion, or run N-step cycles (move N mm, dwell S s, repeat).
3. Send `M502` then `M500` once from the console to reset EEPROM to firmware defaults
   before the first use.

## Direction convention

`+Y` is treated as "front" (toward the operator). To invert everything at once, set
`PLUS_Y_IS_NEAR = False` in `app/ystage/gui.py`.

## Tests

```powershell
.venv\Scripts\python tests\test_robot_fake.py
.venv\Scripts\python tests\test_cycle_fake.py
```

Both scripts replace `serial.Serial` with an in-process fake and print `OK` on success.

## License

MIT — see `LICENSE`.
