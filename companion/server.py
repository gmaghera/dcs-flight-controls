"""
DCS Flight Controls Companion Server (Zero external dependencies)
- Receives lightweight UDP telemetry from DCS Export.lua on 127.0.0.1:8766
- Auto-parses live .diff.lua profiles from modules/ and global/mouse/
- Serves a dark-cockpit 1024x600 Nest Hub dashboard on http://localhost:8765
"""

import json
import os
import re
import socket
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse, parse_qs

try:
    import win_keys
except ImportError:
    win_keys = None

COMPANION_DIR = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.dirname(COMPANION_DIR)
WEB_DIR = os.path.join(COMPANION_DIR, "web")

HTTP_HOST = "0.0.0.0"
HTTP_PORT = 8765
UDP_HOST = "127.0.0.1"
UDP_PORT = 8766

# Plain-English physical locations for every VKB Gladiator NXT EVO (SCG Premium Right) control
VKB_PHYSICAL = {
    "JOY_BTN1":  ("Main Trigger — Half-Pull (Stage 1)", "Trigger", 303, 111, "right"),
    "JOY_BTN2":  ("Main Trigger — Full Squeeze (Stage 2)", "Trigger", 303, 111, "right"),
    "JOY_BTN3":  ("Red Round Button (below top-left)", "Grip Face", 86, 66, "left"),
    "JOY_BTN4":  ("Side Index-Knuckle Button", "Side Grip", 300, 74, "right"),
    "JOY_BTN5":  ("Bottom Pinky Button", "Side Grip", 278, 174, "right"),
    "JOY_BTN6":  ("Center Hat — Push UP", "Grip Face", 105, 57, "right"),
    "JOY_BTN7":  ("Center Hat — Push RIGHT", "Grip Face", 105, 57, "right"),
    "JOY_BTN8":  ("Center Hat — Push DOWN", "Grip Face", 105, 57, "right"),
    "JOY_BTN9":  ("Center Hat — Push LEFT", "Grip Face", 105, 57, "right"),
    "JOY_BTN10": ("Center Hat — Push STRAIGHT IN", "Grip Face", 105, 57, "right"),
    "JOY_BTN11": ("Top-Right Hat — Push UP", "Grip Face", 116, 35, "right"),
    "JOY_BTN12": ("Top-Right Hat — Push RIGHT", "Grip Face", 116, 35, "right"),
    "JOY_BTN13": ("Top-Right Hat — Push DOWN", "Grip Face", 116, 35, "right"),
    "JOY_BTN14": ("Top-Right Hat — Push LEFT", "Grip Face", 116, 35, "right"),
    "JOY_BTN15": ("Top-Right Hat — Push STRAIGHT IN", "Grip Face", 116, 35, "right"),
    "JOY_BTN16": ("Left-Side Thumb Hat — Push UP", "Thumb Hat", 111, 110, "left"),
    "JOY_BTN17": ("Left-Side Thumb Hat — Push RIGHT", "Thumb Hat", 111, 110, "left"),
    "JOY_BTN18": ("Left-Side Thumb Hat — Push DOWN", "Thumb Hat", 111, 110, "left"),
    "JOY_BTN19": ("Left-Side Thumb Hat — Push LEFT", "Thumb Hat", 111, 110, "left"),
    "JOY_BTN20": ("Left-Side Thumb Hat — Push STRAIGHT IN", "Thumb Hat", 111, 110, "left"),
    "JOY_BTN21": ("Upper Flip Trigger — Push UP/FWD", "Trigger", 323, 97, "right"),
    "JOY_BTN22": ("Upper Flip Trigger — Pull BACK/DN", "Trigger", 323, 97, "right"),
    "JOY_BTN23": ("Right Base Dial — Scroll UP", "Base", 252, 267, "right"),
    "JOY_BTN24": ("Right Base Dial — Scroll DOWN", "Base", 252, 267, "right"),
    "JOY_BTN25": ("Left Base Switch — Flip UP", "Base", 186, 286, "left"),
    "JOY_BTN26": ("Left Base Switch — Flip DOWN", "Base", 186, 286, "left"),
    "JOY_BTN27": ("Middle Top Base Button (F2)", "Base", 206, 240, "right"),
    "JOY_BTN28": ("Left Top Base Button (F1)", "Base", 183, 244, "left"),
    "JOY_BTN29": ("Right Top Base Button (F3)", "Base", 229, 237, "right"),
    "JOY_BTN_POV1_U": ("Top-Left Ministick (8-Way POV)", "View", 87, 35, "left"),
    "JOY_X":  ("Stick Tilt Left / Right", "Axes", 148, 200, "left"),
    "JOY_Y":  ("Stick Tilt Forward / Back", "Axes", 148, 200, "left"),
    "JOY_RZ": ("Stick Twist Left / Right", "Axes", 148, 200, "left"),
    "JOY_Z":  ("Center Base Lever", "Base", 229, 279, "left"),
    "JOY_RX": ("Top-Left Ministick — Analog L/R (Red LED)", "Grip Face", 87, 35, "left"),
    "JOY_RY": ("Top-Left Ministick — Analog U/D (Red LED)", "Grip Face", 87, 35, "left"),
}

PROFILES = {
    "ah-64d-cpg": {
        "title": "AH-64D Apache — CP/G (Front Seat)",
        "short": "AH-64D CP/G",
        "diagram": "/diagrams/ah-64d_cpg_diagram.png",
        "stick": [
            os.path.join(REPO_ROOT, "modules", "ah-64d", "profiles", "VKB_Gladiator_EVO_R_AH64D_CPG_Profile.diff.lua"),
            os.path.join(REPO_ROOT, "modules", "ah-64d", "profiles", "VKB_Gladiator_EVO_R_AH64D_AI_Menu_Profile.diff.lua"),
        ],
        "keyboard": [
            os.path.join(REPO_ROOT, "modules", "ah-64d", "profiles", "Keyboard_AH64D_CPG_Profile.diff.lua"),
        ],
        "extra": [
            {"device": "Keyboard", "control": "2", "where": "Top-left number row", "action": "Occupy CP/G Front Seat", "group": "Cockpit"},
            {"device": "Keyboard", "control": "1", "where": "Top-left number row", "action": "Occupy Pilot Back Seat", "group": "Cockpit"},
            {"device": "Keyboard", "control": "I", "where": "Keyboard default", "action": "IHADSS Helmet Monocle Show / Hide", "group": "View"},
            {"device": "Keyboard", "control": "RShift + K", "where": "Keyboard default", "action": "Open / Close Kneeboard ([ / ] flips pages)", "group": "Cockpit"},
            {"device": "Keyboard", "control": "LShift + F10", "where": "Keyboard default", "action": "Cycle Unit Labels (All / Chevrons / Off)", "group": "View"},
            {"device": "Mouse", "control": "Forward Side Thumb Button", "where": "Mouse side button (MOUSE_BTN5)", "action": "Toggle Clickable Cursor / Mouse Look (LAlt+C)", "group": "Cockpit"},
        ],
    },
    "ah-64d-plt": {
        "title": "AH-64D Apache — Pilot (Back Seat)",
        "short": "AH-64D Pilot",
        "diagram": "/diagrams/ah-64d_plt_diagram.png",
        "stick": [
            os.path.join(REPO_ROOT, "modules", "ah-64d", "profiles", "VKB_Gladiator_EVO_R_AH64D_PLT_Profile.diff.lua"),
            os.path.join(REPO_ROOT, "modules", "ah-64d", "profiles", "VKB_Gladiator_EVO_R_AH64D_AI_Menu_Profile.diff.lua"),
        ],
        "keyboard": [],
        "extra": [
            {"device": "Keyboard", "control": "1 / 2", "where": "Top-left number row", "action": "Switch Pilot (1) / CP/G (2) Seat", "group": "Cockpit"},
            {"device": "Keyboard", "control": "I", "where": "Keyboard default", "action": "IHADSS Helmet Monocle Show / Hide", "group": "View"},
            {"device": "Keyboard", "control": "RShift + K", "where": "Keyboard default", "action": "Open / Close Kneeboard ([ / ] flips pages)", "group": "Cockpit"},
            {"device": "Mouse", "control": "Forward Side Thumb Button", "where": "Mouse side button (MOUSE_BTN5)", "action": "Toggle Clickable Cursor / Mouse Look (LAlt+C)", "group": "Cockpit"},
        ],
    },
    "ka-50-iii": {
        "title": "Ka-50 III Black Shark",
        "short": "Ka-50 III",
        "diagram": "/diagrams/ka-50-iii_diagram.png",
        "stick": [
            os.path.join(REPO_ROOT, "modules", "ka-50-iii", "profiles", "VKB_Gladiator_EVO_R_Ka50_III_Profile.diff.lua"),
        ],
        "keyboard": [],
        "extra": [
            {"device": "Keyboard", "control": "RShift + K", "where": "Keyboard default", "action": "Open / Close Kneeboard ([ / ] flips pages)", "group": "Cockpit"},
            {"device": "Mouse", "control": "Forward Side Thumb Button", "where": "Mouse side button (MOUSE_BTN5)", "action": "Toggle Clickable Cursor / Mouse Look (LAlt+C)", "group": "Cockpit"},
        ],
    },
}

DIAGRAM_FILES = {
    "ah-64d_cpg_diagram.png": os.path.join(REPO_ROOT, "modules", "ah-64d", "diagrams", "ah-64d_cpg_diagram.png"),
    "ah-64d_plt_diagram.png": os.path.join(REPO_ROOT, "modules", "ah-64d", "diagrams", "ah-64d_plt_diagram.png"),
    "ka-50-iii_diagram.png": os.path.join(REPO_ROOT, "modules", "ka-50-iii", "diagrams", "ka-50-iii_diagram.png"),
}

_telemetry_lock = threading.Lock()
_telemetry = {
    "connected": False,
    "aircraft": "NONE",
    "seat": -1,
    "gs_kts": 0,
    "ias_kts": 0,
    "agl_ft": 0,
    "msl_ft": 0,
    "hdg": 0,
    "vvi_fpm": 0,
    "last_rx": 0.0,
}


# Display state for the cast-only Hub screen (changed from /remote, never by touch)
_ui_lock = threading.Lock()
_ui = {"mod": "ah-64d-cpg", "view": "stick-combat", "query": "", "theme": "dark", "rev": 0}
VALID_MODS = {"ah-64d-cpg", "ah-64d-plt", "ka-50-iii"}
VALID_VIEWS = {"stick-combat", "stick-base", "george", "hud", "weapons", "lookup", "diagram"}
VALID_THEMES = {"dark", "light"}


def _auto_module_for(aircraft, seat=-1):
    with _ui_lock:
        target = None
        if "Ka-50" in aircraft:
            target = "ka-50-iii"
        elif "AH-64D" in aircraft:
            if seat == 0:
                target = "ah-64d-plt"
            elif seat == 1:
                target = "ah-64d-cpg"
            elif not _ui["mod"].startswith("ah-64d"):
                target = "ah-64d-plt"
        if target and _ui["mod"] != target:
            _ui["mod"] = target
            _ui["rev"] += 1


def parse_diff_lua(path, device_label):
    entries = []
    if not os.path.exists(path):
        return entries
    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        content = f.read()

    for block in content.split('\n\t\t["')[1:]:
        name_m = re.search(r'\["name"\]\s*=\s*"([^"]+)"', block)
        if not name_m:
            continue
        action_name = name_m.group(1).strip()

        m_add = re.search(r'\["(?:added|changed)"\]\s*=\s*\{(.*?)\n\t\t\t\},', block, re.S)
        if not m_add:
            continue
        sub = m_add.group(1)
        key_m = re.search(r'\["key"\]\s*=\s*"([^"]+)"', sub)
        if not key_m:
            continue
        key = key_m.group(1)
        refs = re.findall(r'"(LShift|RShift|LCtrl|RCtrl|LAlt|RAlt|LWin|RWin)"', sub)

        # Collapse the 8 POV1 directions into one clean entry
        if key.startswith("JOY_BTN_POV1_") and key != "JOY_BTN_POV1_U":
            continue

        if device_label == "Stick":
            phys = VKB_PHYSICAL.get(key)
            where = phys[0] if phys else key
            group = phys[1] if phys else "Stick"
            if key == "JOY_BTN_POV1_U":
                action_name = "Look Around Cockpit (8-Way Pan)"
            entries.append({
                "device": "Stick",
                "key": key,
                "control": where,
                "where": key,
                "action": action_name,
                "group": group,
            })
        else:
            combo_str = " + ".join(refs + [key]) if refs else key
            entries.append({
                "device": "Keyboard",
                "key": combo_str,
                "control": combo_str,
                "where": "Keyboard",
                "action": action_name,
                "group": "Keyboard",
            })
    return entries


def load_all_controls():
    out = {}
    for mod_key, cfg in PROFILES.items():
        items = []
        seen_stick_keys = set()
        for p in cfg["stick"]:
            for e in parse_diff_lua(p, "Stick"):
                if e["key"] not in seen_stick_keys:
                    seen_stick_keys.add(e["key"])
                    items.append(e)
        for p in cfg["keyboard"]:
            items.extend(parse_diff_lua(p, "Keyboard"))
        items.extend(cfg["extra"])

        # Build compact button map keyed by JOY_BTN* for visual stick map
        stick_map = {e["key"]: e["action"] for e in items if e["device"] == "Stick"}
        out[mod_key] = {
            "title": cfg["title"],
            "short": cfg["short"],
            "diagram": cfg["diagram"],
            "stick_map": stick_map,
            "items": items,
        }
    return out


def udp_listener():
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    sock.bind((UDP_HOST, UDP_PORT))
    sock.settimeout(1.0)
    while True:
        try:
            data, _ = sock.recvfrom(4096)
            msg = json.loads(data.decode("utf-8", errors="ignore"))
            with _telemetry_lock:
                if msg.get("stopped"):
                    _telemetry["connected"] = False
                    _telemetry["aircraft"] = "NONE"
                    _telemetry["seat"] = -1
                else:
                    new_ac = msg.get("aircraft", "UNKNOWN")
                    new_seat = int(msg.get("seat", -1))
                    if new_ac != _telemetry["aircraft"] or new_seat != _telemetry["seat"]:
                        _auto_module_for(new_ac, new_seat)
                    _telemetry["connected"] = True
                    _telemetry["aircraft"] = new_ac
                    _telemetry["seat"] = new_seat
                    _telemetry["gs_kts"] = int(msg.get("gs_kts", 0))
                    _telemetry["ias_kts"] = int(msg.get("ias_kts", 0))
                    _telemetry["agl_ft"] = int(msg.get("agl_ft", 0))
                    _telemetry["msl_ft"] = int(msg.get("msl_ft", 0))
                    _telemetry["hdg"] = int(msg.get("hdg", 0))
                    _telemetry["vvi_fpm"] = int(msg.get("vvi_fpm", 0))
                    _telemetry["last_rx"] = time.time()
        except socket.timeout:
            with _telemetry_lock:
                if _telemetry["connected"] and (time.time() - _telemetry["last_rx"] > 4.0):
                    _telemetry["connected"] = False
        except Exception:
            pass


class CompanionHandler(BaseHTTPRequestHandler):
    def log_message(self, fmt, *args):
        pass  # Silent background server

    def _send_json(self, obj, code=200):
        body = json.dumps(obj).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _send_file(self, path, content_type):
        if not os.path.exists(path):
            self.send_error(404)
            return
        with open(path, "rb") as f:
            data = f.read()
        self.send_response(200)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        parsed = urlparse(self.path).path
        if parsed in ("/", "/index.html"):
            self._send_file(os.path.join(WEB_DIR, "index.html"), "text/html; charset=utf-8")
        elif parsed == "/remote":
            self._send_file(os.path.join(WEB_DIR, "remote.html"), "text/html; charset=utf-8")
        elif parsed in ("/ipad", "/ipad/"):
            self._send_file(os.path.join(WEB_DIR, "ipad.html"), "text/html; charset=utf-8")
        elif parsed == "/manifest.json":
            self._send_file(os.path.join(WEB_DIR, "manifest.json"), "application/manifest+json")
        elif parsed == "/api/state":
            with _telemetry_lock:
                snap = dict(_telemetry)
            with _ui_lock:
                snap["ui"] = dict(_ui)
            if win_keys:
                proc, _, is_dcs = win_keys.get_foreground_info()
                snap["dcs_focused"] = is_dcs
                snap["focused_app"] = proc
            else:
                snap["dcs_focused"] = False
                snap["focused_app"] = ""
            self._send_json(snap)
        elif parsed == "/api/set":
            qs = parse_qs(urlparse(self.path).query, keep_blank_values=True)
            with _ui_lock:
                if "mod" in qs and qs["mod"][0] in VALID_MODS:
                    _ui["mod"] = qs["mod"][0]
                if "view" in qs and qs["view"][0] in VALID_VIEWS:
                    _ui["view"] = qs["view"][0]
                if "theme" in qs and qs["theme"][0] in VALID_THEMES:
                    _ui["theme"] = qs["theme"][0]
                if "q" in qs:
                    _ui["query"] = qs["q"][0][:60]
                    if _ui["query"].strip():
                        _ui["view"] = "lookup"
                    elif _ui["view"] == "lookup":
                        _ui["view"] = "stick-combat"
                _ui["rev"] += 1
                out = dict(_ui)
            self._send_json(out)
        elif parsed == "/api/controls":
            self._send_json(load_all_controls())
        elif parsed.startswith("/diagrams/"):
            fname = parsed.split("/diagrams/", 1)[1]
            if fname in DIAGRAM_FILES:
                self._send_file(DIAGRAM_FILES[fname], "image/png")
            else:
                self.send_error(404)
        elif parsed.startswith("/assets/"):
            fname = os.path.basename(parsed.split("/assets/", 1)[1])
            if fname.endswith(".png"):
                ctype = "image/png"
            elif fname.endswith(".svg"):
                ctype = "image/svg+xml"
            else:
                ctype = "application/octet-stream"
            self._send_file(os.path.join(WEB_DIR, fname), ctype)
        else:
            self.send_error(404)

    def do_POST(self):
        parsed = urlparse(self.path).path
        if parsed == "/api/key":
            try:
                length = int(self.headers.get("Content-Length", "0"))
                raw = self.rfile.read(min(length, 2048)).decode("utf-8", errors="ignore")
                body = json.loads(raw) if raw else {}
                combo = str(body.get("combo", "")).strip()
            except Exception:
                self._send_json({"ok": False, "reason": "bad_request"}, code=400)
                return
            if not win_keys:
                self._send_json({"ok": False, "reason": "unsupported_os"}, code=500)
                return
            res = win_keys.send_dcs_combo(combo)
            self._send_json(res, code=200)
        else:
            self.send_error(404)


def main():
    t = threading.Thread(target=udp_listener, daemon=True)
    t.start()
    srv = ThreadingHTTPServer((HTTP_HOST, HTTP_PORT), CompanionHandler)
    print(f"[DCS Companion] Live on http://localhost:{HTTP_PORT} (UDP telemetry on {UDP_HOST}:{UDP_PORT})")
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        srv.shutdown()


if __name__ == "__main__":
    main()
