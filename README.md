# DCS Flight Controls & Profiles Repository

This workspace stores, manages, and documents custom flight controller mappings, diagrams, and camera view configurations across DCS World aircraft modules.

---

## Workspace Structure

```
dcs-flight-controls/
├── README.md                      # Overview, hardware specs & global DCS view tuning
├── docs/
│   └── vkb_springless_helicopter_guide.md  # Physical mod, dry clutches & DCS trim reference
├── global/
│   ├── view/
│   │   └── View.lua               # Global camera pan speed & acceleration tuning
│   └── templates/
│       └── VKB-Sim Gladiator NXT R (Fixed).svg  # Patched template for Joystick Diagrams
├── modules/
│   ├── ka-50-iii/
│   │   ├── README.md              # Ka-50 III specific mapping guide, charts & trim setup
│   │   ├── diagrams/              # Exported high-res visual control diagrams (PNG & SVG)
│   │   │   ├── ka-50-iii_diagram.png
│   │   │   └── ka-50-iii_diagram.svg
│   │   └── profiles/
│   │       └── VKB_Gladiator_EVO_R_Ka50_III_Profile.diff.lua
│   ├── ah-64d/
│       ├── README.md              # AH-64D Apache guide, springless cyclic setup & George AI
│       ├── training_program.md    # Fun-first Apache learning program (PLT & CP/G)
│       ├── diagrams/              # Exported high-res visual control diagrams (PNG & SVG)
│       │   ├── ah-64d_plt_diagram.png
│       │   └── ah-64d_plt_diagram.svg
│       └── profiles/
│           ├── VKB_Gladiator_EVO_R_AH64D_PLT_Profile.diff.lua
│           ├── VKB_Gladiator_EVO_R_AH64D_CPG_Profile.diff.lua
│           └── VKB_Gladiator_EVO_R_AH64D_AI_Menu_Profile.diff.lua
│   └── f-15c/
│       ├── README.md              # F-15C Eagle guide, springless neutral pocket & BVR radar
│       ├── training_program.md    # Fun-first F-15C learning program (BVR, CAC & Bear Trap)
│       ├── diagrams/              # Exported high-res visual control diagrams (PNG & SVG)
│       │   ├── f-15c_diagram.png
│       │   └── f-15c_diagram.svg
│       └── profiles/
│           └── VKB_Gladiator_EVO_R_F15C_Profile.diff.lua
└── scripts/
    ├── deploy_to_dcs.ps1          # One-click deployment & kneeboard sync script
    └── export_diagram.py          # Headless renderer for Joystick Diagrams SVG/PNG
```

---

## Hardware Configuration (Gladiator NXT EVO SCG Premium Right)

- **Device ID**: `VKBsim Gladiator EVO R {AF3F6570-CFAF-11f1-8001-444553540000}`
- **Grip**: SCG Premium Right (Space Combat Grip)
- **Cyclic Gimbals**: Centering springs removed; nylon dry clutches tightened for true dampened helicopter cyclic feel. See [`docs/vkb_springless_helicopter_guide.md`](docs/vkb_springless_helicopter_guide.md) for full physical tuning and Nyogel 767A damping notes.
- **Deadzone Recommendation**: In VKB Device Config (*Profile -> Axes*), set a User Deadzone (`Dz`) of `4` to `6` on X and Y axes to prevent micro-drifting when resting near center.
- **Fixed-Wing Springless Tuning**: Fixed-wing profiles (like `F-15C`) apply a profile-only center deadzone (`6%`) and curvature (`22`) inside DCS so the dry-clutch springless stick has a clean neutral pocket without touching VKBDevCfg or the `0`/`0` linear helicopter curves.
- **DCS Trimmer Modes**: Both modules (`Ka-50 III` and `AH-64D`) are configured to **"JOYSTICK WITHOUT SPRINGS AND FFB"** (Method `2`) in DCS `options.lua`. Rudder pedals retain spring return.
- **Base Layout**:
  - **Left Switch (`Sw1` / `JOY_BTN25` & `JOY_BTN26`)**: Momentary 2-way toggle switch (Cockpit Zoom In/Out).
  - **Center Lever (`JOY_Z`)**: Throttle / Collective axis (Slider, non-inverted).
  - **Right Rotary Wheel (`En1` / `JOY_BTN23` & `JOY_BTN24`)**: Rotary encoder dial.
  - **Base Push Buttons (`F1` / `F2` / `F3`)**: `JOY_BTN28`, `JOY_BTN27`, `JOY_BTN29`.
- **Mouse Clickable Cockpit**: Standardized on **`MOUSE_BTN5`** (forward side thumb button) across `Default`, `AH-64D Pilot`, `AH-64D CP/G`, `Ka-50 III`, and `Ka-50` via [`global/mouse/Mouse.diff.lua`](global/mouse/Mouse.diff.lua).
- **Twist Rudder (`JOY_RZ`)**: Inverted in VKBDevCfg firmware (`Profile -> Axes -> Logical Axes -> Inv` checked), non-inverted (`invert = false`) in DCS.
- **A1 Ministick**: Configured in 8-way POV mode for cockpit camera pan without head tracking. Center push mapped to `JOY_BTN30` (`Center View`) with zero tempo delay.

---

## Global Cockpit View Tuning (`View.lua`)

To permanently make the slow, smooth camera pan speed active by default without needing to press `LCtrl + ]`:
- Target path: `%USERPROFILE%\Saved Games\DCS\Config\View\View.lua`
```lua
CockpitKeyboardAccelerationSlow = 10.0
CockpitKeyboardAccelerationNormal = 10.0  -- Set to 10.0 so DCS boots directly into smooth pan
CockpitKeyboardAccelerationFast = 80.0
```

---

## Active Modules

- [Ka-50 III Black Shark](modules/ka-50-iii/README.md)
- [AH-64D Apache](modules/ah-64d/README.md) ([Fun-First Learning Program](modules/ah-64d/training_program.md))
- [F-15C Eagle (Flaming Cliffs)](modules/f-15c/README.md) ([Fun-First Learning Program](modules/f-15c/training_program.md))
