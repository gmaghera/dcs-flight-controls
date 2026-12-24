# VKB Gladiator NXT EVO (SCG Premium Right) — DCS AH-64D Apache Pilot Setup Guide

This guide documents the button and axis mappings, springless cyclic flight dynamics, trimmer behavior, and George AI integration for flying the **Boeing AH-64D Apache** (Pilot seat) using a single **VKB Gladiator NXT EVO** stick without head tracking or VR.

> [!TIP]
> New to the module or short on time? Follow the [**Fun-First AH-64D Learning Program**](training_program.md) for bite-sized Pilot & CP/G sessions tailored to this setup.

---

## 1. Quick Import into DCS

- **Pilot Profile File**: [`profiles/VKB_Gladiator_EVO_R_AH64D_PLT_Profile.diff.lua`](profiles/VKB_Gladiator_EVO_R_AH64D_PLT_Profile.diff.lua)
  - Target: `%USERPROFILE%\Saved Games\DCS\Config\Input\AH-64D_BLK_II_PLT\joystick\ VKBsim Gladiator EVO R   {AF3F6570-CFAF-11f1-8001-444553540000}.diff.lua`
- **Copilot/Gunner (CP/G) Joystick Profile**: [`profiles/VKB_Gladiator_EVO_R_AH64D_CPG_Profile.diff.lua`](profiles/VKB_Gladiator_EVO_R_AH64D_CPG_Profile.diff.lua) *(Dedicated TEDAC layout)*
  - Target: `%USERPROFILE%\Saved Games\DCS\Config\Input\AH-64D_BLK_II_CPG\joystick\ VKBsim Gladiator EVO R   {AF3F6570-CFAF-11f1-8001-444553540000}.diff.lua`
- **Copilot/Gunner (CP/G) Keyboard Profile**: [`profiles/Keyboard_AH64D_CPG_Profile.diff.lua`](profiles/Keyboard_AH64D_CPG_Profile.diff.lua) *(Full TEDAC LHG/RHG backup binds)*
  - Target: `%USERPROFILE%\Saved Games\DCS\Config\Input\AH-64D_BLK_II_CPG\keyboard\Keyboard.diff.lua`
- **George AI Menu Profile File**: [`profiles/VKB_Gladiator_EVO_R_AH64D_AI_Menu_Profile.diff.lua`](profiles/VKB_Gladiator_EVO_R_AH64D_AI_Menu_Profile.diff.lua)
  - Target: `%USERPROFILE%\Saved Games\DCS\Config\Input\AH-64D_BLK_II_AI_Menu\joystick\ VKBsim Gladiator EVO R   {AF3F6570-CFAF-11f1-8001-444553540000}.diff.lua`
- **Rendered Visual Diagrams**:
  - Pilot: [`diagrams/ah-64d_plt_diagram.png`](diagrams/ah-64d_plt_diagram.png) *(also synced to DCS Kneeboard)*
  - CP/G (TEDAC): [`diagrams/ah-64d_cpg_diagram.png`](diagrams/ah-64d_cpg_diagram.png) *(also synced to DCS Kneeboard)*

> [!TIP]
> You can deploy all three profiles automatically using our workspace deployment script:
> ```powershell
> .\scripts\deploy_to_dcs.ps1 -Aircraft ah-64d
> ```
> Or manually inside DCS: **Options → Controls → AH-64D Pilot**, click any cell in the **VKBsim Gladiator EVO R** column, and click **Load Profile**.

---

## 2. Visual Control Layout

![AH-64D Apache Flight Controls Diagram](diagrams/ah-64d_plt_diagram.png)

```mermaid
flowchart TB
    subgraph GripTop["SCG Premium Grip — Face & Hats"]
        A1["<b>A1 Ministick (Top-Left) — Cockpit View</b><br/>• <b>8-Way POV:</b> Cockpit Camera Pan (Smooth View.lua)"]
        A2["<b>A2 Red Button (JOY_BTN3)</b><br/>George AI — TADS Store Target"]
        A4["<b>A4 Hat (Top-Right) — Weapon Action Switch (WAS)</b><br/>• <b>Up (BTN11):</b> WAS Gun (30mm Area Weapon)<br/>• <b>Right (BTN12):</b> WAS Missile (AGM-114 Hellfire)<br/>• <b>Left (BTN14):</b> WAS Rockets (Hydra 70mm)<br/>• <b>Down (BTN13):</b> WAS Air-to-Air (ATAS Stinger)<br/>• <b>Push (BTN15):</b> SSS Depress (FLT Page on Left MPD)"]
        A3["<b>A3 Hat (Center) — Force Trim & Hold Modes</b><br/>• <b>Up (BTN6):</b> Force Trim Release (R/Up)<br/>• <b>Left (BTN9):</b> Attitude / Position / Velocity Hold (AT/Left)<br/>• <b>Right (BTN7):</b> Altitude Hold (AL/Right)<br/>• <b>Down (BTN8):</b> Disengage Hold Modes (D/Down)<br/>• <b>Push (BTN10):</b> Trimmer Reset"]
    end

    subgraph GripTriggers["Triggers & Side Controls"]
        T1["<b>Main 2-Stage Trigger (JOY_BTN1 / BTN2)</b><br/>• <b>Stage 1 (BTN1):</b> Weapons Trigger First Detent<br/>• <b>Stage 2 (BTN2):</b> Weapons Trigger Second Detent (Fire Selected Weapon)"]
        B1["<b>B1 Side Index Button (JOY_BTN4)</b><br/>Dispense Flares (CMWS)"]
        C1["<b>C1 Thumb Hat (Left Side) — George AI Helper</b><br/>• <b>Up / Down (BTN16 / BTN18):</b> Next / Prev Target or Weapon<br/>• <b>Left / Right (BTN19 / BTN17):</b> Weapon Submode / ROE<br/>• <b>Push (BTN20):</b> George AI Show / Hide Toggle (Both Seats)"]
        RF["<b>Rapid-Fire Trigger</b><br/>• <b>Push Up/Fwd (BTN21):</b> SSS Up (Transition / Cruise — FPV)<br/>• <b>Pull Down/Back (BTN22):</b> SSS Down (Hover / Bob-Up)"]
        D1["<b>D1 Pinky Button (JOY_BTN5)</b><br/>Center View (Instant)"]
    end

    subgraph BaseControls["Gladiator EVO Base Controls"]
        Z["<b>Center Wheel (JOY_Z)</b><br/>Collective Pitch (Slider: Yes, Invert: No)"]
        SW1["<b>Sw1 (Left Switch) — Smooth Cockpit FOV Zoom</b><br/>• <b>Flip Up (BTN25):</b> Zoom In (Slow)<br/>• <b>Flip Down (BTN26):</b> Zoom Out (Slow)"]
        EN1["<b>Encoder 1 (Right Dial) — HDU/TDU Contrast</b><br/>• <b>Scroll Up (BTN23):</b> Contrast +<br/>• <b>Scroll Down (BTN24):</b> Contrast -"]
        FBTNS["<b>Top Base Push Buttons</b><br/>• <b>F1 (BTN28):</b> Tail Wheel Lock / Unlock (Crucial for taxiing)<br/>• <b>F2 (BTN27):</b> IHADSS Monocle Toggle (Show / Hide)<br/>• <b>F3 (BTN29):</b> George AI Consent / Multifunctional Input"]
    end
```

---

## 3. Flying with a Springless Stick (Damped Cyclic)

Removing the X and Y centering springs and tightening the EVO's nylon dry clutches creates a true helicopter cyclic feel: the stick stays where you leave it and does not bounce back to center. For complete physical adjustment, Nyogel 767A grease, and VKBDevCfg deadzone recommendations, see [`docs/vkb_springless_helicopter_guide.md`](../../docs/vkb_springless_helicopter_guide.md).

### Critical DCS Special Option (`options.lua`)
In **DCS World → Options → Special → AH-64D**:
- **Cyclic Trimming Method**: **`JOYSTICK WITHOUT SPRINGS AND FFB`** (`Value = 2`)
  > [!IMPORTANT]
  > If left on the default *Central Position Trimmer Mode*, DCS will freeze your controls after pressing trim until you return the stick to center—which a springless stick cannot do! Setting this to **Option 2** makes trimming instantaneous and smooth.
- **Pedals Trimming Method**:
  - Set to **`CENTRAL POSITION TRIMMER MODE`** (`Value = 1`) so you can trim out left hover torque and immediately relax your wrist twist (`JOY_RZ`) back to center without an instant-trim double-yaw kick.

### Trimming Technique with Springless Cyclic
1. Move the stick smoothly to establish your desired pitch and roll attitude.
2. Momentarily tap (blip) **`A3 Up` (`JOY_BTN6`)** — Force Trim Release.
3. Release the button and simply let go of the stick or keep your hand relaxed. The cyclic stays in position and the Flight Management Computer (FMC) immediately establishes the new trim reference.

---

## 4. FMC & SCAS Autopilot Hold Modes (`A3 Hat`)

The Apache is equipped with a digital Stability and Control Augmentation System (SCAS) and Hold Modes:

- **`A3 Up` (`JOY_BTN6`) — Force Trim Release (R/Up)**:  
  Interrupts the magnetic trim brakes. Hold while maneuvering, release to set new trim.
- **`A3 Left` (`JOY_BTN9`) — Attitude / Velocity / Position Hold (AT/Left)**:  
  - **In Hover (0–5 kts)**: Engages **Position Hold** over the ground.
  - **Transitional (6–40 kts)**: Engages **Velocity Hold** along your ground speed vector.
  - **Forward Flight (>40 kts)**: Engages **Attitude Hold** (maintains pitch and bank).
- **`A3 Right` (`JOY_BTN7`) — Altitude Hold (AL/Right)**:  
  Engages collective altitude hold (Radar altimeter below 1,428 ft AGL; Barometric above).
- **`A3 Down` (`JOY_BTN8`) — Disengage Hold Modes (D/Down)**:  
  Cancels active Attitude, Position, Velocity, or Altitude hold modes back to pure SCAS dampening.
- **`A3 Push` (`JOY_BTN10`) — Trimmer Reset**:  
  Returns trim center to default.

---

## 5. George AI Copilot/Gunner Guide (`C1 Hat` & `F3`)

When flying solo as pilot, the George AI in the front seat manages weapons, laser designation, and target tracking:

1. **Open / Close George AI**: Press **`C1 Push`** (`JOY_BTN20`) to toggle the George AI interface open or closed in both Pilot and CP/G seats.
2. **Select Weapons & ROE**:
   - **`C1 Up / Down` (`BTN16 / BTN18`)**: Cycle through detected target lists or weapon types.
   - **`C1 Left / Right` (`BTN19 / BTN17`)**: Toggle ROE (Free Fire / Hold Fire) and weapon submodes.
3. **Authorize / Consent**: Press **`F3`** (`BTN29`) for George AI Multifunctional Input (Center) / fire consent.
4. **Store Target**: Press **`A2 (Red Button)` (`BTN3`)** to store the current TADS line-of-sight into the navigation database.

---

## 6. Complete Button & Axis Reference Table

### Axes (`axisDiffs`)
| Physical Axis | DCS Input | Label | AH-64D Command | Deadzone | Curvature | Slider / Invert |
| :--- | :--- | :--- | :--- | :---: | :---: | :--- |
| **Cyclic Pitch** | `JOY_Y` | `Pitch` | `Cyclic Pitch` | `0` | `0` (Linear) | Normal |
| **Cyclic Roll** | `JOY_X` | `Roll` | `Cyclic Roll` | `0` | `0` (Linear) | Normal |
| **Stick Twist** | `JOY_RZ` | `Rudder (Yaw)` | `Rudder` | `2` (`0.02`) | `28` (`0.28`), Sat Y `85%` (`0.85`) | Normal (Invert in VKB firmware) |
| **Center Wheel** | `JOY_Z` | `Collective Pitch` | `Collective` | `0` | `User Curve (0, 14, 28, 38, 45, 50, 55, 62, 72, 86, 100)` | **Slider: Yes, Invert: No** |

### Buttons & Hats (`keyDiffs`)
| VKB Control | DCS Button | Diagram Label | AH-64D Command | Tactical Purpose |
| :--- | :--- | :--- | :--- | :--- |
| **Trigger Stage 1** | `JOY_BTN1` | `Trigger Detent 1` | `Weapons Trigger Switch - FIRST DETENT` | Video HUD cue / laser designation prep |
| **Trigger Stage 2** | `JOY_BTN2` | `Trigger Detent 2` | `Weapons Trigger Switch - SECOND DETENT` | Full squeeze fires the selected weapon (Gun/Rockets/Missiles) |
| **A2 (Red Button)** | `JOY_BTN3` | `Store Target` | `George AI - TADS Store Target` | Stores target location to navigation system |
| **B1 (Index Side)** | `JOY_BTN4` | `Dispense Flares` | `Flare Dispense Button - Depress` | Immediate countermeasure flare release |
| **D1 (Pinky Button)** | `JOY_BTN5` | `Center View` | `View Center` | Instantly re-centers cockpit camera (`Num 5`) |
| **A1 Ministick (POV)**| `POV1` (8-way) | `View Up/Dn/L/R` | `View Up/Down/Left/Right slow` | Smooth 8-way cockpit camera panning |
| **A3 Hat Up** | `JOY_BTN6` | `Force Trim (FTR)` | `Force Trim/Hold Mode Switch - R/Up` | Helicopter cyclic Force Trim Release |
| **A3 Hat Left** | `JOY_BTN9` | `Attitude Hold (AT)` | `Force Trim/Hold Mode Switch - AT/Left` | Autopilot Attitude / Position / Velocity hold |
| **A3 Hat Right** | `JOY_BTN7` | `Altitude Hold (AL)` | `Force Trim/Hold Mode Switch - AL/Right` | Collective radar/barometric altitude hold |
| **A3 Hat Down** | `JOY_BTN8` | `Disengage Hold` | `Force Trim/Hold Mode Switch - D/Down` | Disengages active hold modes |
| **A3 Hat Push** | `JOY_BTN10` | `Trim Reset` | `Trimmer - Reset` | Resets cyclic and pedal trim to default |
| **A4 Hat Up** | `JOY_BTN11` | `WAS Gun` | `Weapons Action Switch - G/Up` | Selects 30mm M230 Area Weapon System |
| **A4 Hat Right** | `JOY_BTN12` | `WAS Missile` | `Weapons Action Switch - M/Right` | Selects AGM-114 Hellfire missiles |
| **A4 Hat Down** | `JOY_BTN13` | `WAS Air-to-Air` | `Weapons Action Switch - A/Down` | Selects ATAS Stinger missiles |
| **A4 Hat Left** | `JOY_BTN14` | `WAS Rockets` | `Weapons Action Switch - R/Left` | Selects Hydra 70mm 2.75" unguided rockets |
| **A4 Hat Push** | `JOY_BTN15` | `SSS: FLT Page` | `Symbology Select Switch - Depress` | Opens Flight (FLT) page on Left MPD |
| **Rapid-Fire Push Up** | `JOY_BTN21` | `SSS: Trans/Cruise` | `Symbology Select Switch - Up` | Toggles Transition / Cruise (FPV) IHADSS modes |
| **Rapid-Fire Pull Down** | `JOY_BTN22` | `SSS: Hover/Bob` | `Symbology Select Switch - Down` | Toggles Hover / Bob-Up IHADSS modes |
| **C1 Hat Up/Dn/L/R** | `JOY_BTN16/18/19/17` | `George AI Up/Dn/L/R` | `George AI - Up/Down/Left/Right` | Navigates George AI target and weapon menus |
| **C1 Hat Push** | `JOY_BTN20` | `George AI Toggle` | `George AI - Show/Hide` & `Hide` | Toggles George AI interface open/closed in all seats/modes |
| **Sw1 Up / Down** | `JOY_BTN25 / 26` | `Zoom In (Slow) / Out` | `Zoom in slow` / `Zoom out slow` | Continuous smooth cockpit FOV zoom |
| **En1 Up / Down** | `JOY_BTN23 / 24` | `HDU Contrast + / -` | `IHADSS CON Control Knob` (PLT) / `TDU CON` (CP/G) | Adjusts HDU / TDU display contrast |
| **F1 Base Button** | `JOY_BTN28` | `Tail Wheel Lock` | `Tail Wheel Lock/Unlock Button - Depress` | Unlocks tail wheel for taxiing; locks for takeoff/landing |
| **F2 Base Button** | `JOY_BTN27` | `IHADSS Monocle` | `IHADSS show` | Toggles right-eye helmet monocle on/off |
| **F3 Base Button** | `JOY_BTN29` | `George AI Consent` | `George AI - Multifunctional Input (Center)` | Confirms target selection / fire consent |
