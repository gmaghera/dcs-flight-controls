# VKB Gladiator NXT EVO (SCG Premium Right) — DCS Ka-50 III Setup Guide

This guide documents the button and axis mappings, trimmer behavior, and tuning for flying the **Kamov Ka-50 Black Shark III** using a single **VKB Gladiator NXT EVO** stick without head tracking or VR.

---

## 1. Quick Import into DCS

- **Standalone Profile File**: [`profiles/VKB_Gladiator_EVO_R_Ka50_III_Profile.diff.lua`](profiles/VKB_Gladiator_EVO_R_Ka50_III_Profile.diff.lua)
- **Rendered Visual Diagram**: [`diagrams/ka-50-iii_diagram.png`](diagrams/ka-50-iii_diagram.png) *(also synced to DCS Kneeboard)*
- **Live DCS Target Location**: `%USERPROFILE%\Saved Games\DCS\Config\Input\Ka-50 III\joystick\ VKBsim Gladiator EVO R   {AF3F6570-CFAF-11f1-8001-444553540000}.diff.lua`

> [!TIP]
> To load this profile into DCS manually:
> 1. Open DCS → **Options** → **Controls** → **Ka-50 III**.
> 2. Click any cell in the **VKBsim Gladiator EVO R** column.
> 3. Click **Load Profile** and browse to `profiles/VKB_Gladiator_EVO_R_Ka50_III_Profile.diff.lua`.

---

## 2. Visual Control Layout

![Ka-50 III Black Shark Joystick Diagram](diagrams/ka-50-iii_diagram.png)

```mermaid
flowchart TB
    subgraph GripTop["SCG Premium Grip — Face & Hats"]
        A1["<b>A1 Ministick (Top-Left) — Cockpit View</b><br/>• <b>8-Way POV:</b> Cockpit Camera Pan"]
        A2["<b>A2 Red Button (JOY_BTN3)</b><br/>Release Weapons (Vikhr / Rockets / Bombs)"]
        A4["<b>A4 Hat (Top-Right) — Optics, Auto-Turn & HMS</b><br/>• <b>Up (BTN11):</b> Shkval 23x Zoom<br/>• <b>Down (BTN13):</b> Shkval 7x Wide<br/>• <b>Right (BTN12):</b> Auto-Turn to Target<br/>• <b>Left (BTN14):</b> Target Mode Reset<br/>• <b>Push (BTN15):</b> Uncage Shkval / Designate"]
        A3["<b>A3 Hat (Center) — Shkval Slew & Lock</b><br/>• <b>Up (BTN6):</b> Shkval Slew Up<br/>• <b>Down (BTN8):</b> Shkval Slew Down<br/>• <b>Left (BTN9):</b> Shkval Slew Left<br/>• <b>Right (BTN7):</b> Shkval Slew Right<br/>• <b>Push (BTN10):</b> Lock Target (Enter)"]
    end

    subgraph GripTriggers["Triggers & Side Buttons"]
        T1["<b>Main 2-Stage Trigger (JOY_BTN1 / BTN2)</b><br/>• <b>Stage 1 (BTN1):</b> Collective Brake (Assign Altitude Lever)<br/>• <b>Stage 2 (BTN2):</b> Gun Fire (30mm Cannon)"]
        RF["<b>Rapid-Fire Trigger (Index Flip)</b><br/>• <b>Push Up/Fwd (BTN21):</b> Hover On/Off (Auto-Hover)<br/>• <b>Pull Down/Back (BTN22):</b> Route Mode Engage/Disengage"]
        B1["<b>B1 Side Index Button (JOY_BTN4)</b><br/>Trimmer (Press/Hold & Release)"]
        C1["<b>C1 Thumb Hat — Stations & Countermeasures</b><br/>• <b>Left (BTN19):</b> Pylons: Inward<br/>• <b>Right (BTN17):</b> Pylons: Outward<br/>• <b>Up (BTN16):</b> Pylons: All<br/>• <b>Down (BTN18):</b> UV-26 Dispense Flares<br/>• <b>Push (BTN20):</b> Gun Select"]
        D1["<b>D1 Pinky Button (JOY_BTN5)</b><br/>Center View (Instant)"]
    end

    subgraph BaseControls["Gladiator EVO Base Controls"]
        Z["<b>Center Wheel (JOY_Z)</b><br/>Collective Pitch (Slider, non-inverted)"]
        SW1["<b>Sw1 (Left Switch) - Smooth Continuous Zoom</b><br/>• <b>Flip Up (BTN23):</b> Zoom In (Slow)<br/>• <b>Flip Down (BTN24):</b> Zoom Out (Slow)"]
        EN1["<b>Encoder 1 (Right Wheel) - Shkval Target Box Size</b><br/>• <b>Scroll Up (BTN25):</b> Target Box +<br/>• <b>Scroll Down (BTN26):</b> Target Box -"]
        FBTNS["<b>Top Base Buttons (F1 / F2 / F3)</b><br/>• <b>F1 (BTN28):</b> Trimmer Reset<br/>• <b>F2 (BTN27):</b> Helmet-Mounted Sight (HMS) On/Off<br/>• <b>F3 (BTN29):</b> Landing Gear Lever"]
    end
```

---

## 3. Complete Button & Axis Reference Table

### Axes (`axisDiffs`)
| Physical Axis | DCS Input | Diagram Label | Ka-50 III Command | Deadzone | Curvature | Sat X / Y | Slider / Invert |
| :--- | :--- | :--- | :--- | :---: | :---: | :---: | :--- |
| **Stick Pitch** | `JOY_Y` | `Pitch` | `Flight Control Cyclic Pitch` | `0` | `0` (Linear) | `100` / `100` | Normal |
| **Stick Roll** | `JOY_X` | `Roll` | `Flight Control Cyclic Roll` | `0` | `0` (Linear) | `100` / `100` | Normal |
| **Stick Twist** | `JOY_RZ` | `Rudder (Yaw)` | `Flight Control Rudder` | `3` (`0.03`) | `20` (`0.20`) | `100` / `100` | Normal |
| **Base Wheel** | `JOY_Z` | `Collective Pitch` | `Flight Control Collective` | `0` | `0` | `100` / `100` | **Slider: Yes, Invert: No** |

### Grip & Base Buttons (`keyDiffs`)
| VKB Control | DCS Button | Diagram Label | Ka-50 III Command | Tactical Purpose |
| :--- | :--- | :--- | :--- | :--- |
| **Trigger Stage 1** | `JOY_BTN1` | `Collective Brake` | `Collective brake - Assign altitude lever` | Squeeze when changing altitude / engaging hover (`F`) |
| **Trigger Stage 2** | `JOY_BTN2` | `Gun Fire` | `Gun fire` | Full squeeze fires the 2A42 30mm cannon (`Space`) |
| **A2 (Red Button)** | `JOY_BTN3` | `Release Weapons` | `Release weapons` | Launches Vikhr ATGM, rockets, or bombs (`RAlt+Space`) |
| **B1 (Index Side)** | `JOY_BTN4` | `Trimmer` | `Trimmer` | Primary helicopter cyclic trim (`T`) |
| **D1 (Pinky)** | `JOY_BTN5` | `Center View` | `Center View` | Instantly re-centers cockpit camera (`Num 5`) |
| **Rapid-Fire Push Up** | `JOY_BTN21` | `Hover On/Off` | `Hover On/Off` | Engages/disengages Auto-Hover without taking hand off stick (`LAlt+T`) |
| **Rapid-Fire Pull Down** | `JOY_BTN22` | `Route Mode` | `Engage/Disengage Route Mode` | Engages/disengages Route Follow on the grip (`R`) |
| **A1 Ministick (POV)** | `POV1` (8-way) | `View Up/Dn/L/R` | `View Up/Down/Left/Right slow` | Smooth 8-way cockpit camera panning (including diagonals) |
| **A3 Hat Up/Right/Down/Left** | `JOY_BTN6/7/8/9` | `Shkval Up/Right/Down/Left` | `KU-31 Shkval slew up/right/down/left` | Slews Shkval optics while keeping `A1` dedicated to cockpit view |
| **A3 Hat Push** | `JOY_BTN10` | `Lock Target` | `Lock target` | Locks Shkval on target (`Enter`) |
| **A4 Hat Up / Down** | `JOY_BTN11 / 13` | `Shkval 23x Zoom` / `7x Wide` | `Shkval Narrow View 23x` / `Wide View 7x` | Switches Shkval magnification (`=` / `-`) |
| **A4 Hat Right** | `JOY_BTN12` | `Auto-Turn Target` | `Button Automatic turn on target mode` | Autopilot automatically yaws nose onto Shkval line-of-sight (`A`) |
| **A4 Hat Left** | `JOY_BTN14` | `Target Reset` | `Button Targeting mode reset` | Resets targeting system / clears lock (`Backspace`) |
| **A4 Hat Push** | `JOY_BTN15` | `Uncage Shkval` | `Uncage SHKVAL, designate target` | Uncages the Shkval and designates the target (`O`) |
| **C1 Hat Up / Right / Left** | `JOY_BTN16/17/19` | `Pylons: All / Outward / Inward` | `Weapon selection all / outward / inward` | Selects All (`U`), Outward (`Y`), or Inward (`I`) weapon stations |
| **C1 Hat Down** | `JOY_BTN18` | `Dispense Flares` | `UV-26 Start dispensing` | Dispenses countermeasure flares immediately (`Insert`) |
| **C1 Hat Push** | `JOY_BTN20` | `Gun Select` | `Gun Select` | Selects the 2A42 30mm cannon (`C`) |
| **Sw1 Up / Down** (left switch) | `JOY_BTN25 / 26` | `Zoom In (Slow)` / `Zoom Out (Slow)` | `Zoom in slow` / `Zoom out slow` | Smooth continuous cockpit FOV zoom switch (hold up/down to zoom smoothly) |
| **Encoder 1 (En1) Up / Down** (right wheel) | `JOY_BTN23 / 24` | `Target Box +` / `Target Box -` | `TV Target frame Increase size` / `Decrease size` | Adjusts Shkval tracking gate size (`]` / `[`) to match vehicle dimensions |
| **Base F1 / F2 / F3** | `JOY_BTN28/27/29` | `Trimmer Reset` / `HMS On/Off` / `Gear Lever` | `Trimmer reset` / `HMS On/Off` / `Gear lever` | Resets trim (`LCtrl+T`), toggles HMS (`H`), toggles landing gear (`G`) |

---

## 4. Ka-50 III Special Options Settings (`options.lua`)

In `%USERPROFILE%\Saved Games\DCS\Config\options.lua`, verify under **Options → Special → Ka-50 III**:
```lua
["Ka-50"] = {
    ["Ka50PedalsYawReqReset"] = false,
    ["Ka50RudderTrimmer"] = false,
    ["Ka50TrimmingMethod"] = 2,  -- JOYSTICK WITHOUT SPRINGS AND FFB
},
["Ka-50_3"] = {
    ["CPLocalList"] = "english",
    ["Ka50PedalsYawReqReset"] = false,
    ["Ka50RudderTrimmer"] = false,
    ["Ka50TrimmingMethod"] = 2,  -- JOYSTICK WITHOUT SPRINGS AND FFB
    ["helmetCircleDisplacement"] = 11,
    ["hmdEye"] = 1,
},
```

> [!IMPORTANT]
> **Springless Cyclic Trimming (Method `2`)**:
> With pitch and roll springs removed and dry clutches tightened (see [`docs/vkb_springless_helicopter_guide.md`](../../docs/vkb_springless_helicopter_guide.md)):
> - **Trimmer Mode `JOYSTICK WITHOUT SPRINGS AND FFB` (`2`)**: When you press and release `Trimmer` (`B1`), DCS instantly synchronizes the autopilot heading/attitude hold to the current stick position without requiring you to return the stick to center.
> - **Do NOT use `Central Position` (`1`)**: Method `1` requires returning the stick to center to re-engage control authority. On a springless stick with dry clutches, this causes the controls to freeze or jump uncontrollably.

> [!WARNING]
> **Twist Rudder Setup**:
> Because you use the Gladiator EVO's **twist axis (`JOY_RZ`)** (which retains its centering spring) rather than physical floor pedals:
> - **Uncheck `Rudder Trimmer` (`Ka50RudderTrimmer = false`)**: Prevents the helicopter from locking your wrist twist angle into virtual pedal trim every time you press `Trimmer` (`B1`).
> - **Uncheck `Pedals Trimmer Reset` (`Ka50PedalsYawReqReset = false`)**: Prevents yaw authority from locking out after releasing trim.
