# VKB Gladiator NXT EVO (SCG Premium Right) — DCS F-15C Eagle Setup Guide

This guide documents the button and axis mappings, springless stick tuning, autopilot workflow, and BVR radar controls for flying the **McDonnell Douglas F-15C Eagle** (Flaming Cliffs) using a single **VKB Gladiator NXT EVO** stick without centering springs, head tracking, or VR.

> [!TIP]
> Ready to jump in? Follow the [**Fun-First F-15C Learning Program**](training_program.md) for bite-sized sorties built around your installed **N22YF 16-mission training pack**, Instant Action intercepts, and the **Bear Trap** campaign.

---

## 1. Quick Import into DCS

- **Profile File**: [`profiles/VKB_Gladiator_EVO_R_F15C_Profile.diff.lua`](profiles/VKB_Gladiator_EVO_R_F15C_Profile.diff.lua)
- **Live DCS Target Location**: `%USERPROFILE%\Saved Games\DCS\Config\Input\F-15C\joystick\ VKBsim Gladiator EVO R   {AF3F6570-CFAF-11f1-8001-444553540000}.diff.lua`
- **Rendered Visual Diagram**: [`diagrams/f-15c_diagram.png`](diagrams/f-15c_diagram.png)
- **DCS Kneeboard Copy**: `%USERPROFILE%\Saved Games\DCS\Kneeboard\F-15C\af3f6-VKBsim Gladiator EVO R-F-15C.png`

> [!TIP]
> Deploy the profile, render the visual diagram, and sync the F-15C kneeboard automatically with:
> ```powershell
> .\scripts\deploy_to_dcs.ps1 -Aircraft f-15c
> ```
> Or load manually inside DCS: **Options → Controls → F-15C**, click any cell in the **VKBsim Gladiator EVO R** column, click **Load Profile**, and select `profiles/VKB_Gladiator_EVO_R_F15C_Profile.diff.lua`.

---

## 2. Visual Control Layout

![F-15C Eagle Flight Controls Diagram](diagrams/f-15c_diagram.png)

```mermaid
flowchart TB
    subgraph GripTop["SCG Premium Grip — Face & Hats"]
        A1["<b>A1 Ministick (Top-Left) — Cockpit View</b><br/>• <b>8-Way POV:</b> Cockpit Camera Pan (Smooth View.lua)"]
        A2["<b>A2 Red Button (JOY_BTN3)</b><br/>Launch Missile (AIM-120 / AIM-7 / AIM-9)"]
        A4["<b>A4 Hat (Top-Right) — Radar Management</b><br/>• <b>Up (BTN11):</b> Radar Elev Up<br/>• <b>Down (BTN13):</b> Radar Elev Down<br/>• <b>Right (BTN12):</b> RWS / TWS Mode<br/>• <b>Left (BTN14):</b> Unlock / Search<br/>• <b>Push (BTN15):</b> Cycle Missiles"]
        A3["<b>A3 Hat (Center) — TDC Slew & Lock</b><br/>• <b>Up/Dn/L/R (BTN6/8/9/7):</b> TDC Slew<br/>• <b>Push (BTN10):</b> Target Lock"]
    end

    subgraph GripTriggers["Triggers & Side Controls"]
        T1["<b>Main 2-Stage Trigger (JOY_BTN1 / BTN2)</b><br/>• <b>Stage 1 (BTN1):</b> Unbound (Safety Detent)<br/>• <b>Stage 2 (BTN2):</b> Gun Fire (20mm Vulcan)"]
        B1["<b>B1 Side Index Button (JOY_BTN4)</b><br/>Dispense Chaff"]
        C1["<b>C1 Thumb Hat (Left Side) — Combat Modes & Flares</b><br/>• <b>Up (BTN16):</b> Mode: BVR<br/>• <b>Right (BTN17):</b> Mode: CAC Vert<br/>• <b>Left (BTN19):</b> Mode: CAC Bore<br/>• <b>Down (BTN18):</b> Dispense Flares<br/>• <b>Push (BTN20):</b> Gun Funnel"]
        RF["<b>Rapid-Fire Trigger — Autopilot</b><br/>• <b>Push Up/Fwd (BTN21):</b> AP: Att Hold<br/>• <b>Pull Down/Back (BTN22):</b> AP: Alt Hold"]
        D1["<b>D1 Pinky Button (JOY_BTN5)</b><br/>Center View (Instant)"]
    end

    subgraph BaseControls["Gladiator EVO Base Controls"]
        Z["<b>Center Lever (JOY_Z)</b><br/>Thrust (Slider: Yes, Invert: No)"]
        SW1["<b>Sw1 (Left Switch) — Smooth Cockpit FOV Zoom</b><br/>• <b>Flip Up (BTN25):</b> Zoom In (Slow)<br/>• <b>Flip Down (BTN26):</b> Zoom Out (Slow)"]
        EN1["<b>Encoder 1 (Right Dial) — Radar Display Range</b><br/>• <b>Scroll Up (BTN23):</b> Radar Range -<br/>• <b>Scroll Down (BTN24):</b> Radar Range +"]
        FBTNS["<b>Top Base Push Buttons</b><br/>• <b>F1 (BTN28):</b> Airbrake<br/>• <b>F2 (BTN27):</b> Flaps Up/Down<br/>• <b>F3 (BTN29):</b> Landing Gear"]
    end
```

---

## 3. Flying the F-15C on a Springless Stick (No Springs & No Head Tracking)

The **F-15C Eagle** is the strongest fixed-wing match in Flaming Cliffs for a springless dry-clutch stick and monitor-only setup:

1. **CAS Automatic 1G Pitch Trim**: Unlike the Su-27, Su-33, MiG-29, or Su-25A—which force you to constantly re-trim pitch whenever airspeed changes—the F-15C's Control Augmentation System automatically holds 1G trim across speeds.
2. **Heads-Forward BVR Dominance**: Beyond Visual Range intercepts rely on the AN/APG-63 radar, TWS, and fire-and-forget AIM-120C AMRAAMs directly in front of your nose rather than close-in off-boresight head tracking.
3. **Profile-Only "Neutral Pocket" Tuning**: This profile applies **`Deadzone = 6%` (`0.06`)** and **`Curvature = 22` (`0.22`)** on `JOY_X` and `JOY_Y` strictly inside DCS. That gives you a forgiving tactile-free neutral zone near center without changing VKBDevCfg firmware or touching your `0`/`0` linear helicopter curves (`AH-64D` and `Ka-50 III`).
4. **Controls Indicator Muscle Memory (`RCtrl + Enter`)**: Toggle the bottom-left control position overlay during your first couple of flights so you can visually feel where the `6%` neutral pocket sits when you level the wings.

### "Park on Autopilot" Workflow (`Rapid-Fire` Trigger)
Whenever you want to read the radar, manage missiles, or look down at the kneeboard hands-free without risking subtle pitch/roll drift:
1. Establish level flight (wings level, nose on horizon).
2. Flip **`Rapid-Fire Up` (`JOY_BTN21`)** — engages **Attitude Hold** (locks pitch and bank).
3. Flip **`Rapid-Fire Down` (`JOY_BTN22`)** — engages **Altitude Hold** (locks barometric altitude).
   > [!IMPORTANT]
   > In the DCS F-15C, **Altitude Hold requires Attitude Hold to be engaged first.**
4. Flip **`Rapid-Fire Up` (`JOY_BTN21`)** again (or press **`LAlt + 9`** on the keyboard) to disengage autopilot and resume manual flight.

---

## 4. Complete Button & Axis Reference Table

### Axes (`axisDiffs`)
| Physical Axis | DCS Input | Label | F-15C Command | Deadzone | Curvature | Slider / Invert |
| :--- | :--- | :--- | :--- | :---: | :---: | :--- |
| **Stick Pitch** | `JOY_Y` | `Pitch` | `Pitch` | `6%` (`0.06`) | `22` (`0.22`) | Normal |
| **Stick Roll** | `JOY_X` | `Roll` | `Roll` | `6%` (`0.06`) | `22` (`0.22`) | Normal |
| **Stick Twist** | `JOY_RZ` | `Rudder` | `Rudder` | `3%` (`0.03`) | `20` (`0.20`) | Normal (Invert in VKB firmware) |
| **Center Lever** | `JOY_Z` | `Thrust` | `Thrust` | `0%` | `0` (Linear) | **Slider: Yes, Invert: No** *(flip Invert in DCS if reversed)* |

### Buttons & Hats (`keyDiffs`)
| VKB Control | DCS Button | Diagram Label | F-15C Command | Tactical Purpose |
| :--- | :--- | :--- | :--- | :--- |
| **Trigger Stage 1** | `JOY_BTN1` | *(blank)* | *(Unbound)* | Physical safety detent before firing the cannon |
| **Trigger Stage 2** | `JOY_BTN2` | `Gun Fire (20mm)` | `Weapon Fire` | Full squeeze fires the M61A1 20mm Vulcan cannon |
| **A2 (Red Button)** | `JOY_BTN3` | `Launch Missile` | `Weapon Release` | Fires selected AIM-120 / AIM-7 / AIM-9 missile |
| **B1 (Index Side)** | `JOY_BTN4` | `Dispense Chaff` | `Countermeasures Chaff Dispense` | Releases chaff against radar-guided missiles |
| **D1 (Pinky Button)** | `JOY_BTN5` | `Center View` | `View Center` | Instantly re-centers cockpit camera (`Num 5`) |
| **A1 Ministick (POV)** | `POV1` (8-way) | `View Up/Dn/L/R` | `View Up/Down/Left/Right slow` | Smooth 8-way cockpit camera panning |
| **A3 Hat Up/R/Dn/L** | `JOY_BTN6/7/8/9` | `TDC Slew Up/R/Dn/L` | `Target Designator Up/Right/Down/Left` | Slews radar cursor over contacts on the VSD |
| **A3 Hat Push** | `JOY_BTN10` | `Target Lock` | `Target Lock` | Locks radar contact under the TDC (`STT` / `TWS`) |
| **A4 Hat Up** | `JOY_BTN11` | `Radar Elev Up` | `Scan Zone Up` | Raises radar antenna scan elevation |
| **A4 Hat Right** | `JOY_BTN12` | `RWS / TWS Mode` | `Radar RWS/TWS Mode Select` | Toggles Range While Search and Track While Scan |
| **A4 Hat Down** | `JOY_BTN13` | `Radar Elev Down` | `Scan Zone Down` | Lowers radar antenna scan elevation |
| **A4 Hat Left** | `JOY_BTN14` | `Unlock / Search` | `Radar - Return To Search/NDTWS` | Breaks lock / returns radar to search |
| **A4 Hat Push** | `JOY_BTN15` | `Cycle Missiles` | `Weapon Change` | Cycles between AIM-120, AIM-7, and AIM-9 |
| **C1 Hat Up** | `JOY_BTN16` | `Mode: BVR` | `(2) Beyond Visual Range Mode` | Enters BVR radar combat mode |
| **C1 Hat Right** | `JOY_BTN17` | `Mode: CAC Vert` | `(3) Close Air Combat Vertical Scan Mode` | Auto-locks targets in vertical scan corridor |
| **C1 Hat Down** | `JOY_BTN18` | `Dispense Flares` | `Countermeasures Flares Dispense` | Releases flares against IR missiles |
| **C1 Hat Left** | `JOY_BTN19` | `Mode: CAC Bore` | `(4) Close Air Combat Bore Mode` | Auto-locks targets straight ahead on HUD |
| **C1 Hat Push** | `JOY_BTN20` | `Gun Funnel` | `Cannon` | Selects 20mm gun funnel / Lead Computing sight |
| **Rapid-Fire Push Up** | `JOY_BTN21` | `AP: Att Hold` | `Autopilot - Attitude Hold` | Toggles Attitude Hold (engage before Alt Hold) |
| **Rapid-Fire Pull Down** | `JOY_BTN22` | `AP: Alt Hold` | `Autopilot - Altitude Hold` | Locks current barometric altitude |
| **En1 Scroll Up / Down** | `JOY_BTN23 / 24` | `Radar Range - / +` | `Display Zoom In / Out` | Decreases / increases VSD radar display range |
| **Sw1 Up / Down** | `JOY_BTN25 / 26` | `Zoom In / Out (Slow)` | `Zoom in slow` / `Zoom out slow` | Continuous smooth cockpit FOV zoom |
| **F2 Base Button** | `JOY_BTN27` | `Flaps Up/Down` | `Flaps Up/Down` | Toggles takeoff/landing flaps |
| **F1 Base Button** | `JOY_BTN28` | `Airbrake` | `Airbrake` | Extends / retracts dorsal speedbrake |
| **F3 Base Button** | `JOY_BTN29` | `Landing Gear` | `Landing Gear Up/Down` | Raises / lowers landing gear |

---

## 5. Essential Left-Hand Keyboard Cheat Sheet

| Key | F-15C Function | When to Use |
| :--- | :--- | :--- |
| `I` | Radar On / Off | Power up radar after takeoff or go silent |
| `E` | ECM Jammer | Toggle internal AN/ALQ-135 jammer against distant threats |
| `1` | Navigation / ILS Mode | Return HUD to NAV/ILS steering cues for RTB and landing |
| `W` | Wheel Brake | Hold during landing rollout and taxi stops |
| `S` | Nose Gear Maneuvering Range | Hold for tighter nose-wheel steering turns while taxiing |
| `LAlt + 9` | Autopilot Disengage (Hard) | Instant full autopilot disconnect back to manual stick |
| `RCtrl + Enter` | Controls Indicator | Shows live virtual stick position to feel the `6%` neutral pocket |
| `RShift + K` | Kneeboard On / Off | Opens in-cockpit kneeboard (`[` / `]` to flip pages) |
| `RShift + L` | Electric Power | Optional cold start step 1 |
| `RAlt + Home` / `RCtrl + Home` | Start Right / Left Engine | Optional cold start step 2 (after electric power) |
| `RCtrl + , / . / ; / /` | Manual Roll / Pitch Trim | Trim out asymmetric missile load if needed |
