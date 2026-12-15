#!/usr/bin/env python3
"""
XLR8 GUI - A simple Tkinter front-end for the XLR8 Android fastboot/ADB toolkit.

Wraps the adb/fastboot binaries shipped in this repo and the aplc.py
pattern-lock cracker behind a desktop GUI, instead of requiring users to
run .bat files or raw commands by hand.

Note: adb/fastboot actions require a physical Android device connected
over USB and the platform-appropriate adb/fastboot binary for your OS.
"""
import os
import shlex
import subprocess
import sys
import threading
import tkinter as tk
from tkinter import filedialog, scrolledtext, ttk

REPO_ROOT = os.path.dirname(os.path.abspath(__file__))


def tool_path(name):
    """Resolve a bundled tool, preferring a native binary for this OS."""
    candidates = [name, f"{name}.exe"] if sys.platform != "win32" else [f"{name}.exe", name]
    for candidate in candidates:
        path = os.path.join(REPO_ROOT, candidate)
        if os.path.isfile(path):
            return path
    return name  # fall back to PATH


class XLR8GUI(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("XLR8 - Android Fastboot/ADB Toolkit")
        self.geometry("720x520")
        self.minsize(640, 440)

        self._build_widgets()

    def _build_widgets(self):
        header = tk.Label(
            self, text="XLR8", font=("Helvetica", 20, "bold")
        )
        header.pack(pady=(10, 0))
        sub = tk.Label(
            self,
            text="Factory Reset Protection / Fastboot utility toolkit",
            font=("Helvetica", 10),
        )
        sub.pack(pady=(0, 10))

        notebook = ttk.Notebook(self)
        notebook.pack(fill="both", expand=True, padx=10, pady=10)

        notebook.add(self._build_device_tab(notebook), text="Device Actions")
        notebook.add(self._build_recovery_tab(notebook), text="Flash Recovery")
        notebook.add(self._build_pattern_tab(notebook), text="Pattern Cracker")

        self.log = scrolledtext.ScrolledText(self, height=10, state="disabled")
        self.log.pack(fill="both", expand=False, padx=10, pady=(0, 10))

    # ---- shared helpers -------------------------------------------------
    def append_log(self, text):
        self.log.configure(state="normal")
        self.log.insert("end", text + "\n")
        self.log.see("end")
        self.log.configure(state="disabled")

    def run_command_async(self, cmd):
        self.append_log(f"$ {' '.join(shlex.quote(c) for c in cmd)}")

        def worker():
            try:
                result = subprocess.run(
                    cmd, cwd=REPO_ROOT, capture_output=True, text=True, timeout=30
                )
                output = (result.stdout or "") + (result.stderr or "")
                self.append_log(output.strip() or "(no output)")
            except FileNotFoundError:
                self.append_log(f"[error] '{cmd[0]}' not found. "
                                 f"Connect a device and ensure platform tools are installed.")
            except Exception as exc:  # noqa: BLE001 - surface any failure to the log
                self.append_log(f"[error] {exc}")

        threading.Thread(target=worker, daemon=True).start()

    # ---- Device Actions tab ----------------------------------------------
    def _build_device_tab(self, parent):
        frame = ttk.Frame(parent)

        actions = [
            ("List ADB devices", [tool_path("adb"), "devices"]),
            ("List Fastboot devices", [tool_path("fastboot"), "devices"]),
            ("Reboot to Bootloader", [tool_path("adb"), "reboot", "bootloader"]),
            ("Reboot to Recovery", [tool_path("adb"), "reboot", "recovery"]),
            ("Reboot to EDL Mode", [tool_path("adb"), "reboot", "edl"]),
            ("Unlock Bootloader", [tool_path("fastboot"), "oem", "unlock"]),
        ]
        for i, (label, cmd) in enumerate(actions):
            btn = ttk.Button(frame, text=label, command=lambda c=cmd: self.run_command_async(c))
            btn.grid(row=i // 2, column=i % 2, padx=8, pady=8, sticky="ew")

        frame.columnconfigure(0, weight=1)
        frame.columnconfigure(1, weight=1)
        return frame

    # ---- Flash Recovery tab -----------------------------------------------
    def _build_recovery_tab(self, parent):
        frame = ttk.Frame(parent)

        tk.Label(frame, text="Recovery image (recovery.img):").pack(anchor="w", padx=10, pady=(10, 0))
        path_row = ttk.Frame(frame)
        path_row.pack(fill="x", padx=10, pady=5)

        self.recovery_path_var = tk.StringVar()
        entry = ttk.Entry(path_row, textvariable=self.recovery_path_var)
        entry.pack(side="left", fill="x", expand=True)
        ttk.Button(path_row, text="Browse...", command=self._browse_recovery).pack(side="left", padx=(5, 0))

        ttk.Button(
            frame, text="Flash Recovery (erase + flash + reboot-recovery)",
            command=self._flash_recovery
        ).pack(padx=10, pady=10, anchor="w")

        return frame

    def _browse_recovery(self):
        path = filedialog.askopenfilename(
            title="Select recovery image", filetypes=[("Image files", "*.img"), ("All files", "*.*")]
        )
        if path:
            self.recovery_path_var.set(path)

    def _flash_recovery(self):
        img = self.recovery_path_var.get().strip()
        if not img:
            self.append_log("[error] Select a recovery.img file first.")
            return
        fastboot = tool_path("fastboot")
        self.run_command_async([fastboot, "devices"])
        self.run_command_async([fastboot, "erase", "recovery"])
        self.run_command_async([fastboot, "flash", "recovery", img])
        self.run_command_async([fastboot, "oem", "reboot-recovery"])

    # ---- Pattern Cracker tab -----------------------------------------------
    def _build_pattern_tab(self, parent):
        frame = ttk.Frame(parent)

        tk.Label(frame, text="gesture.key file:").pack(anchor="w", padx=10, pady=(10, 0))
        path_row = ttk.Frame(frame)
        path_row.pack(fill="x", padx=10, pady=5)

        self.gesture_path_var = tk.StringVar()
        entry = ttk.Entry(path_row, textvariable=self.gesture_path_var)
        entry.pack(side="left", fill="x", expand=True)
        ttk.Button(path_row, text="Browse...", command=self._browse_gesture).pack(side="left", padx=(5, 0))

        ttk.Button(frame, text="Crack Pattern", command=self._crack_pattern).pack(padx=10, pady=10, anchor="w")

        return frame

    def _browse_gesture(self):
        path = filedialog.askopenfilename(title="Select gesture.key")
        if path:
            self.gesture_path_var.set(path)

    def _crack_pattern(self):
        gesture = self.gesture_path_var.get().strip()
        if not gesture:
            self.append_log("[error] Select a gesture.key file first.")
            return
        script = os.path.join(REPO_ROOT, "aplc", "aplc.py")
        python2 = "python2" if sys.platform != "win32" else "python"
        self.run_command_async([python2, script, gesture])


def main():
    app = XLR8GUI()
    app.mainloop()


if __name__ == "__main__":
    main()
