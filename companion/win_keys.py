"""
Lightweight Windows DirectInput Scan-Code Key Sender for DCS World.
- Pure Python stdlib (ctypes), zero external dependencies, 0% idle CPU.
- Sends hardware scan codes (KEYEVENTF_SCANCODE) so DCS DirectInput reliably registers keys.
- Safety lock: only sends keys when DCS World is the active foreground window.
"""

import ctypes
from ctypes import wintypes
import os
import threading
import time

INPUT_KEYBOARD = 1
KEYEVENTF_EXTENDEDKEY = 0x0001
KEYEVENTF_KEYUP = 0x0002
KEYEVENTF_SCANCODE = 0x0008
PROCESS_QUERY_LIMITED_INFORMATION = 0x1000

_send_lock = threading.Lock()


class MOUSEINPUT(ctypes.Structure):
    _fields_ = [
        ("dx", wintypes.LONG),
        ("dy", wintypes.LONG),
        ("mouseData", wintypes.DWORD),
        ("dwFlags", wintypes.DWORD),
        ("time", wintypes.DWORD),
        ("dwExtraInfo", ctypes.c_void_p),
    ]


class KEYBDINPUT(ctypes.Structure):
    _fields_ = [
        ("wVk", wintypes.WORD),
        ("wScan", wintypes.WORD),
        ("dwFlags", wintypes.DWORD),
        ("time", wintypes.DWORD),
        ("dwExtraInfo", ctypes.c_void_p),
    ]


class HARDWAREINPUT(ctypes.Structure):
    _fields_ = [
        ("uMsg", wintypes.DWORD),
        ("wParamL", wintypes.WORD),
        ("wParamH", wintypes.WORD),
    ]


class _INPUT_UNION(ctypes.Union):
    _fields_ = [
        ("mi", MOUSEINPUT),
        ("ki", KEYBDINPUT),
        ("hi", HARDWAREINPUT),
    ]


class INPUT(ctypes.Structure):
    _fields_ = [
        ("type", wintypes.DWORD),
        ("u", _INPUT_UNION),
    ]


user32 = ctypes.WinDLL("user32", use_last_error=True)
kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)

user32.SendInput.argtypes = (wintypes.UINT, ctypes.POINTER(INPUT), ctypes.c_int)
user32.SendInput.restype = wintypes.UINT
user32.GetForegroundWindow.restype = wintypes.HWND
user32.GetWindowThreadProcessId.argtypes = (wintypes.HWND, ctypes.POINTER(wintypes.DWORD))
user32.GetWindowThreadProcessId.restype = wintypes.DWORD
user32.GetWindowTextW.argtypes = (wintypes.HWND, wintypes.LPWSTR, ctypes.c_int)
user32.GetWindowTextW.restype = ctypes.c_int

kernel32.OpenProcess.argtypes = (wintypes.DWORD, wintypes.BOOL, wintypes.DWORD)
kernel32.OpenProcess.restype = wintypes.HANDLE
kernel32.CloseHandle.argtypes = (wintypes.HANDLE,)
kernel32.CloseHandle.restype = wintypes.BOOL
kernel32.QueryFullProcessImageNameW.argtypes = (
    wintypes.HANDLE,
    wintypes.DWORD,
    wintypes.LPWSTR,
    ctypes.POINTER(wintypes.DWORD),
)
kernel32.QueryFullProcessImageNameW.restype = wintypes.BOOL

# PS/2 Set 1 hardware scan codes: token -> (scan_code, is_extended, vk_fallback)
KEY_MAP = {
    # Modifiers
    "LShift": (0x2A, False, 0xA0),
    "RShift": (0x36, False, 0xA1),
    "LCtrl": (0x1D, False, 0xA2),
    "RCtrl": (0x1D, True, 0xA3),
    "LAlt": (0x38, False, 0xA4),
    "RAlt": (0x38, True, 0xA5),
    "LWin": (0x5B, True, 0x5B),
    "RWin": (0x5C, True, 0x5C),
    # Numbers
    "1": (0x02, False, 0x31),
    "2": (0x03, False, 0x32),
    "3": (0x04, False, 0x33),
    "4": (0x05, False, 0x34),
    "5": (0x06, False, 0x35),
    "6": (0x07, False, 0x36),
    "7": (0x08, False, 0x37),
    "8": (0x09, False, 0x38),
    "9": (0x0A, False, 0x39),
    "0": (0x0B, False, 0x30),
    # Letters
    "Q": (0x10, False, 0x51),
    "W": (0x11, False, 0x57),
    "E": (0x12, False, 0x45),
    "R": (0x13, False, 0x52),
    "T": (0x14, False, 0x54),
    "Y": (0x15, False, 0x59),
    "U": (0x16, False, 0x55),
    "I": (0x17, False, 0x49),
    "O": (0x18, False, 0x4F),
    "P": (0x19, False, 0x50),
    "A": (0x1E, False, 0x41),
    "S": (0x1F, False, 0x53),
    "D": (0x20, False, 0x44),
    "F": (0x21, False, 0x46),
    "G": (0x22, False, 0x47),
    "H": (0x23, False, 0x48),
    "J": (0x24, False, 0x4A),
    "K": (0x25, False, 0x4B),
    "L": (0x26, False, 0x4C),
    "Z": (0x2C, False, 0x5A),
    "X": (0x2D, False, 0x58),
    "C": (0x2E, False, 0x43),
    "V": (0x2F, False, 0x56),
    "B": (0x30, False, 0x42),
    "N": (0x31, False, 0x4E),
    "M": (0x32, False, 0x4D),
    # Punctuation / Control
    "[": (0x1A, False, 0xDB),
    "]": (0x1B, False, 0xDD),
    "\\": (0x2B, False, 0xDC),
    "Space": (0x39, False, 0x20),
    "Backspace": (0x0E, False, 0x08),
    "Enter": (0x1C, False, 0x0D),
    "Pause": (0x45, False, 0x13),
    # Function keys
    "F1": (0x3B, False, 0x70),
    "F2": (0x3C, False, 0x71),
    "F3": (0x3D, False, 0x72),
    "F10": (0x44, False, 0x79),
}

# Explicit allowlist of safe DCS cockpit keypad shortcuts
ALLOWED_COMBOS = {
    # AH-64D CP/G TEDAC & Sight
    "E", "M", "N", "Z",
    "F", "T", "P", "Q", "X", "G", "H", "R", "O",
    "RShift+S", "RShift+T", "RShift+H", "RShift+F", "RShift+L",
    "LShift+I",
    # Common Cockpit / Views / Kneeboard
    "I", "1", "2", "RShift+K", "[", "]", "\\",
    "F1", "F2", "F10", "LShift+F10", "LShift+LWin+Pause",
    # Ka-50 III
    "RShift+O", "LAlt+T", "Backspace",
}


def get_foreground_info():
    """Returns (process_basename, window_title, is_dcs_focused)."""
    hwnd = user32.GetForegroundWindow()
    if not hwnd:
        return "", "", False

    title_buf = ctypes.create_unicode_buffer(256)
    user32.GetWindowTextW(hwnd, title_buf, 256)
    title = title_buf.value or ""

    pid = wintypes.DWORD(0)
    user32.GetWindowThreadProcessId(hwnd, ctypes.byref(pid))
    proc_name = ""
    if pid.value:
        hproc = kernel32.OpenProcess(PROCESS_QUERY_LIMITED_INFORMATION, False, pid.value)
        if hproc:
            try:
                size = wintypes.DWORD(512)
                buf = ctypes.create_unicode_buffer(512)
                if kernel32.QueryFullProcessImageNameW(hproc, 0, buf, ctypes.byref(size)):
                    proc_name = os.path.basename(buf.value)
            finally:
                kernel32.CloseHandle(hproc)

    low_proc = proc_name.lower()
    low_title = title.lower()
    is_dcs = low_proc in ("dcs.exe", "dcs_updater.exe") or "digital combat simulator" in low_title
    return proc_name or title, title, is_dcs


def _emit_key(token, key_up=False):
    scan, extended, vk = KEY_MAP[token]
    if token == "Pause":
        flags = KEYEVENTF_KEYUP if key_up else 0
        ki = KEYBDINPUT(wVk=vk, wScan=0, dwFlags=flags, time=0, dwExtraInfo=0)
    else:
        flags = KEYEVENTF_SCANCODE
        if extended:
            flags |= KEYEVENTF_EXTENDEDKEY
        if key_up:
            flags |= KEYEVENTF_KEYUP
        ki = KEYBDINPUT(wVk=0, wScan=scan, dwFlags=flags, time=0, dwExtraInfo=0)
    inp = INPUT(type=INPUT_KEYBOARD, u=_INPUT_UNION(ki=ki))
    user32.SendInput(1, ctypes.byref(inp), ctypes.sizeof(INPUT))


def send_dcs_combo(combo):
    """Send an allowlisted key combo to DCS World if DCS is focused."""
    if combo not in ALLOWED_COMBOS:
        return {"ok": False, "reason": "not_allowed", "combo": combo}

    proc_name, _, is_dcs = get_foreground_info()
    if not is_dcs:
        return {
            "ok": False,
            "reason": "dcs_not_focused",
            "focused": proc_name or "Desktop",
            "combo": combo,
        }

    tokens = combo.split("+")
    for tok in tokens:
        if tok not in KEY_MAP:
            return {"ok": False, "reason": "unknown_key", "combo": combo}

    mods = tokens[:-1]
    main_key = tokens[-1]

    with _send_lock:
        for m in mods:
            _emit_key(m, key_up=False)
        if mods:
            time.sleep(0.025)
        _emit_key(main_key, key_up=False)
        time.sleep(0.055)
        _emit_key(main_key, key_up=True)
        if mods:
            time.sleep(0.020)
            for m in reversed(mods):
                _emit_key(m, key_up=True)

    return {"ok": True, "sent": combo, "target": proc_name}
