# VKB Gladiator NXT/EVO — Springless Helicopter Cyclic Guide

A concise reference manual for configuring the VKB Gladiator NXT/EVO joystick without springs for an authentic helicopter cyclic feel in Digital Combat Simulator (DCS World).

---

## 1. Physical Modifications & Gimbal Tuning

* **Spring Removal:** Open the base and entirely remove the tension springs on both the X (Roll) and Y (Pitch) axes. This completely removes the physical center cams.
* **Dry Clutch Dampers:** Tighten the nylon-tipped dry clutch screws on the internal mechanical gimbal. 
    * Adjust the friction tension just enough to overcome the physical gravity weight of your specific grip (e.g., Space Combat / SCG grip).
    * **Result:** The joystick will fluidly remain static in whatever physical offset position you release it in, perfectly mirroring a true helicopter cyclic.
* **Friction Optimization:** If micro-adjustments near the center exhibit a stick-slip ("sticky") sensation, apply a microscopic layer of **Nyogel 767A damping grease** to the mechanical clutch pads to ensure uniform resistance.

---

## 2. Digital Calibration & Sensor Behavior

* **Dynamic Sensor Tracking:** Contactless MaRS (magnetic) sensors will flawlessly track and report the joystick's exact position. Because the return springs are gone, releasing your hand will **not** bring the test values back to the absolute digital center of `32767`.
* **Linear Axis Response (Zero Deadzone & Zero Curvature):**
    * Because a springless dry-clutch cyclic has no mechanical center detent and rests off-center during hover and forward flight, set **Deadzone = `0`** and **Curvature = `0`** on both **Cyclic Pitch (`JOY_Y`)** and **Cyclic Roll (`JOY_X`)** in DCS.
    * This eliminates any artificial "flat spot" or sensitivity step when moving the stick across the geometric center of the base, providing a true 1:1 linear helicopter cyclic response.
    * Keep a small deadzone (`2–3`) and curvature (`18–20`) only on the **Stick Twist (`JOY_RZ`)** rudder axis, which retains its physical return spring.

---

## 3. DCS World Controller Configuration

Standard trimming behavior in DCS expects a spring-loaded joystick that quickly returns to mechanical zero. For a springless damper configuration, you must alter the input logic to avoid catastrophic control doubling.

### Special Module Configuration Steps:
1. Navigate to **Options -> Special** in DCS World.
2. Open the specific helicopter module tab (e.g., **Ka-50 III Black Shark** or **AH-64D**).
3. Locate the **Trimmer Mode** dropdown selector:
   - **Cyclic Trimming Method:** Set to **"JOYSTICK WITHOUT SPRINGS AND FFB"** (Value `2`).
   - **Pedals Trimming Method:** Leave on **"DEFAULT / INSTANT TRIM"** (Value `0`) or **"CENTRAL POSITION TRIMMER MODE"** (Value `1`) if your rudder/twist axis still has centering springs installed.

### Operational Workflow:
* **The New Mechanic:** Maneuver the aircraft into the desired flight attitude. Press and immediately release your mapped cockpit **Trimmer Button** (or Force Trim Release).
* **The Result:** DCS instantly locks the virtual controls / autopilot references at that exact aerodynamic position. Since your physical joystick naturally stays precisely where your hand left it, you do not snap back to center; you simply continue flying smoothly from that exact physical spot.
