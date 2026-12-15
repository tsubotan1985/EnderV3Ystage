"""GUIの起動確認（画面キャプチャして閉じる）。開発用。"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "app"))

from PIL import ImageGrab  # noqa: E402

from ystage.gui import StageApp  # noqa: E402

OUT = os.path.join(os.path.dirname(__file__), "..", "gui_smoke.png")


def main() -> None:
    try:
        import ctypes
        ctypes.windll.shcore.SetProcessDpiAwareness(1)
    except Exception:                                      # noqa: BLE001
        pass
    app = StageApp()
    app.update_idletasks()
    req_w, req_h = app.winfo_reqwidth(), app.winfo_reqheight()
    sw, sh = app.winfo_screenwidth(), app.winfo_screenheight()
    w, h = min(req_w + 16, sw - 80), min(req_h + 16, sh - 80)
    print(f"req={req_w}x{req_h} screen={sw}x{sh} used={w}x{h} scaling={app.tk.call('tk','scaling')}")
    app.geometry(f"{w}x{h}+20+20")
    app.lift()
    app.attributes("-topmost", True)
    app.focus_force()

    def shot() -> None:
        app.update_idletasks()
        x, y = app.winfo_rootx(), app.winfo_rooty()
        ImageGrab.grab(bbox=(x, y, x + app.winfo_width(), y + app.winfo_height())).save(OUT)
        print("saved", OUT)
        app.destroy()

    app.after(2500, shot)
    app.mainloop()


if __name__ == "__main__":
    main()
