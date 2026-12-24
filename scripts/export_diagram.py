"""
Universal DCS Flight Controls Diagram Exporter
Parses .diff.lua profiles from modules/, maps bindings to VKB Gladiator NXT R SVG template,
and renders print-quality high-resolution PNGs to both workspace and DCS Kneeboard.
"""

import ctypes
import html
import os
import re
import shutil
import subprocess

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SVG_TEMPLATE = os.path.join(REPO_ROOT, 'global', 'templates', 'VKB-Sim Gladiator NXT R (Fixed).svg')
EDGE_EXE = r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'
KNEEBOARD_DIR = os.path.expandvars(r'%USERPROFILE%\Saved Games\DCS\Kneeboard')

MODULES_CONFIG = {
    'ah-64d': {
        'profiles': [
            os.path.join(REPO_ROOT, 'modules', 'ah-64d', 'profiles', 'VKB_Gladiator_EVO_R_AH64D_PLT_Profile.diff.lua'),
            os.path.join(REPO_ROOT, 'modules', 'ah-64d', 'profiles', 'VKB_Gladiator_EVO_R_AH64D_AI_Menu_Profile.diff.lua'),
        ],
        'out_dir': os.path.join(REPO_ROOT, 'modules', 'ah-64d', 'diagrams'),
        'svg_name': 'ah-64d_plt_diagram.svg',
        'png_name': 'ah-64d_plt_diagram.png',
        'kneeboard_name': 'af3f6-VKBsim Gladiator EVO R-Ah-64d_blk_ii_plt.png',
        'title': 'AH-64D Apache Pilot (VKB Gladiator EVO R)'
    },
    'ah-64d-cpg': {
        'profiles': [
            os.path.join(REPO_ROOT, 'modules', 'ah-64d', 'profiles', 'VKB_Gladiator_EVO_R_AH64D_CPG_Profile.diff.lua'),
            os.path.join(REPO_ROOT, 'modules', 'ah-64d', 'profiles', 'VKB_Gladiator_EVO_R_AH64D_AI_Menu_Profile.diff.lua'),
        ],
        'out_dir': os.path.join(REPO_ROOT, 'modules', 'ah-64d', 'diagrams'),
        'svg_name': 'ah-64d_cpg_diagram.svg',
        'png_name': 'ah-64d_cpg_diagram.png',
        'kneeboard_name': 'af3f6-VKBsim Gladiator EVO R-Ah-64d_blk_ii_cpg.png',
        'title': 'AH-64D Apache CP/G (VKB Gladiator EVO R)'
    },
    'ka-50-iii': {
        'profiles': [
            os.path.join(REPO_ROOT, 'modules', 'ka-50-iii', 'profiles', 'VKB_Gladiator_EVO_R_Ka50_III_Profile.diff.lua'),
        ],
        'out_dir': os.path.join(REPO_ROOT, 'modules', 'ka-50-iii', 'diagrams'),
        'svg_name': 'ka-50-iii_diagram.svg',
        'png_name': 'ka-50-iii_diagram.png',
        'kneeboard_name': 'af3f6-VKBsim Gladiator EVO R-Ka-50 iii.png',
        'title': 'Ka-50 III Black Shark (VKB Gladiator EVO R)'
    },
    'f-15c': {
        'profiles': [
            os.path.join(REPO_ROOT, 'modules', 'f-15c', 'profiles', 'VKB_Gladiator_EVO_R_F15C_Profile.diff.lua'),
        ],
        'out_dir': os.path.join(REPO_ROOT, 'modules', 'f-15c', 'diagrams'),
        'svg_name': 'f-15c_diagram.svg',
        'png_name': 'f-15c_diagram.png',
        'kneeboard_name': os.path.join('F-15C', 'af3f6-VKBsim Gladiator EVO R-F-15C.png'),
        'title': 'F-15C Eagle (VKB Gladiator EVO R)'
    }
}

def parse_profile(path):
    mappings = {}
    if not os.path.exists(path):
        return mappings

    with open(path, 'r', encoding='utf-8', errors='ignore') as f:
        content = f.read()

    # Split into entries
    # In DCS diff.lua, entries under keyDiffs or axisDiffs start with \t\t["
    blocks = content.split('\n\t\t["')
    for block in blocks:
        name_m = re.search(r'\["name"\]\s*=\s*"([^"]+)"', block)
        if not name_m:
            continue
        name = name_m.group(1).strip()

        # Check button keys: JOY_BTN(\d+) inside ["added"] or ["changed"] blocks only (ignore ["removed"])
        active_part = block.split('["removed"]')[0]
        btn_keys = re.findall(r'\["key"\]\s*=\s*"JOY_BTN(\d+)"', active_part)
        for k in btn_keys:
            mappings[f'BUTTON_{k}'] = name

        # Check axis keys
        axis_keys = re.findall(r'\["key"\]\s*=\s*"(JOY_[A-Z0-9]+)"', active_part)
        for ax in axis_keys:
            if ax == 'JOY_X':
                mappings['AXIS_X'] = name
            elif ax == 'JOY_Y':
                mappings['AXIS_Y'] = name
            elif ax == 'JOY_RZ':
                mappings['AXIS_RZ'] = name
            elif ax == 'JOY_Z':
                mappings['AXIS_Z'] = name

    return mappings

def get_module_replacements(mod_name):
    cfg = MODULES_CONFIG[mod_name]
    replacements = {
        'POV_1_U': 'View Up',
        'POV_1_D': 'View Down',
        'POV_1_L': 'View Left',
        'POV_1_R': 'View Right',
        'POV_1_UR': 'View Up Right',
        'POV_1_UL': 'View Up Left',
        'POV_1_DR': 'View Down Right',
        'POV_1_DL': 'View Down Left',
        'AXIS_X': 'Roll',
        'AXIS_Y': 'Pitch',
        'AXIS_RZ': 'Rudder',
        'AXIS_Z': 'Collective',
    }

    # Load profiles in order (earlier profiles take precedence)
    for p_path in reversed(cfg['profiles']):
        parsed = parse_profile(p_path)
        replacements.update(parsed)

    # Re-apply first profile to ensure primary bindings take precedence
    if cfg['profiles']:
        replacements.update(parse_profile(cfg['profiles'][0]))

    return replacements

def measure_text_px(text: str, font_px: int, font_family: str = 'Arial') -> int:
    """Measure rendered pixel width of text using Win32 GDI."""
    if not text:
        return 0
    hdc = ctypes.windll.user32.GetDC(0)
    try:
        hfont = ctypes.windll.gdi32.CreateFontW(
            -int(font_px), 0, 0, 0, 400, 0, 0, 0, 0, 0, 0, 0, 0, font_family
        )
        old_font = ctypes.windll.gdi32.SelectObject(hdc, hfont)
        sz = (ctypes.c_long * 2)()
        ctypes.windll.gdi32.GetTextExtentPoint32W(hdc, text, len(text), sz)
        ctypes.windll.gdi32.SelectObject(hdc, old_font)
        ctypes.windll.gdi32.DeleteObject(hfont)
        return sz[0]
    finally:
        ctypes.windll.user32.ReleaseDC(0, hdc)


def verify_svg_box_alignment(svg_data: str, mod_name: str) -> bool:
    """
    Verify that all mapped button, POV, and axis labels fit cleanly on a single line
    inside their SVG <foreignObject> bounding boxes without wrapping or overflowing.
    """
    all_ok = True
    items = re.findall(r'<foreignObject.*?</foreignObject>', svg_data)
    # Ignore static diagram headers/footers that exist in the base template
    static_texts = {
        '<>', '8-way Mode', 'X/Y Rotation Axis', 'Mode Switch', 'Sw1', 'En1',
        'Throttle Axis', 'X / Y Axis', 'Z Axis', 'Twist',
        'Created by Joystick Diagrams', 'github.com/Rexeh/joystick-diagrams',
        'VKB Gladiator NXT - Right'
    }

    for item in items:
        raw_text = re.sub(r'<[^>]+>', '', item)
        text = html.unescape(raw_text).replace('\xa0', ' ').strip()
        if not text or text.isdigit() or text in static_texts or len(text) <= 2:
            continue

        widths = [int(w) for w in re.findall(r'width:\s*(\d+)px', item)]
        if not widths or widths[0] > 200:
            continue
        box_w = widths[0]

        # Skip the bottom-right title block (width 162px), which intentionally spans 2 lines
        if box_w == 162:
            continue

        # Determine effective font size in pixels
        if 'size="1"' in item:
            # In HTML/Chromium, <font size="1"> equals 10px (7.5pt)
            font_px = 10
        elif 'font-size: 8px' in item:
            font_px = 8
        elif 'font-size: 9px' in item:
            font_px = 9
        else:
            font_px = 12

        # Allow a 4px margin to account for slight font-metric differences between GDI Arial and DirectWrite Helvetica
        px_width = measure_text_px(text, font_px, 'Arial')
        if px_width > box_w + 4:
            print(
                f"[ERROR] [{mod_name}] Label '{text}' ({px_width}px at {font_px}px font) "
                f"exceeds box width ({box_w}px) and will wrap/misalign!"
            )
            all_ok = False

    if all_ok:
        print(f"[OK] Verified {mod_name} label alignment: all labels fit on a single line within their boxes.")
    return all_ok


def export_module(mod_name):
    cfg = MODULES_CONFIG[mod_name]
    os.makedirs(cfg['out_dir'], exist_ok=True)
    
    replacements = get_module_replacements(mod_name)
    # Automatically strip redundant 'Cyclic ' prefix on X/Y axes so 'Roll / Pitch' fits the 98px combined box
    for ax_key in ('AXIS_X', 'AXIS_Y'):
        if ax_key in replacements and replacements[ax_key].startswith('Cyclic '):
            replacements[ax_key] = replacements[ax_key].replace('Cyclic ', '', 1)
    replacements['TEMPLATE_NAME'] = cfg['title']
    
    with open(SVG_TEMPLATE, 'r', encoding='utf-8', errors='ignore') as f:
        svg_data = f.read()

    for k, v in replacements.items():
        pattern = rf'\b{k}\b'
        svg_data = re.sub(pattern, v, svg_data)

    # Blank out any remaining unmapped placeholders
    svg_data = re.sub(r'\b(BUTTON_\d+|AXIS_[A-Z0-9]+|POV_[A-Z0-9_]+)\b', '', svg_data)

    out_svg_path = os.path.join(cfg['out_dir'], cfg['svg_name'])
    with open(out_svg_path, 'w', encoding='utf-8') as f:
        f.write(svg_data)

    verify_svg_box_alignment(svg_data, mod_name)

    out_png_path = os.path.join(cfg['out_dir'], cfg['png_name'])
    
    # Create HTML wrapper to render SVG full screen with proper dimensions
    html_wrapper = f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
  html, body {{
    margin: 0;
    padding: 0;
    width: 100vw;
    height: 100vh;
    overflow: hidden;
    background-color: #ffffff;
    display: flex;
    justify-content: center;
    align-items: center;
  }}
  svg {{
    width: 100vw;
    height: 100vh;
    display: block;
  }}
</style>
</head>
<body>
{svg_data}
</body>
</html>"""
    
    html_path = os.path.join(cfg['out_dir'], 'render_tmp.html')
    with open(html_path, 'w', encoding='utf-8') as f:
        f.write(html_wrapper)

    if os.path.exists(EDGE_EXE):
        cmd = [
            EDGE_EXE,
            '--headless',
            '--disable-gpu',
            '--hide-scrollbars',
            '--window-size=3276,2286',
            '--default-background-color=ffffffff',
            f'--screenshot={out_png_path}',
            f'file:///{html_path.replace(os.sep, "/")}'
        ]
        try:
            subprocess.run(cmd, capture_output=True, timeout=15)
            print(f"[OK] Rendered {mod_name} diagram -> {out_png_path}")
        except subprocess.TimeoutExpired:
            print(
                f"[ERROR] Edge headless timed out rendering {mod_name} (if running inside a sandbox, "
                f"re-run with BypassSandbox: true)."
            )

        # Clean up temporary HTML
        try:
            os.remove(html_path)
        except OSError:
            pass

        # Sync to DCS Kneeboard
        if os.path.exists(KNEEBOARD_DIR) and os.path.exists(out_png_path):
            target = os.path.join(KNEEBOARD_DIR, cfg['kneeboard_name'])
            os.makedirs(os.path.dirname(target), exist_ok=True)
            shutil.copy2(out_png_path, target)
            print(f"[OK] Synced {mod_name} to Kneeboard -> {target}")

if __name__ == '__main__':
    import sys
    target_mod = sys.argv[1] if len(sys.argv) > 1 else 'all'
    if target_mod == 'all':
        for m in MODULES_CONFIG:
            export_module(m)
    elif target_mod == 'ah-64d':
        export_module('ah-64d')
        export_module('ah-64d-cpg')
    elif target_mod in MODULES_CONFIG:
        export_module(target_mod)
    else:
        print(f"Unknown module '{target_mod}'. Available: {list(MODULES_CONFIG.keys())}")
