# DCS F-15C Eagle — Fun-First Learning Program

A practical, time-boxed progression plan for mastering the **F-15C Eagle** (Flaming Cliffs) with a single **springless VKB Gladiator NXT EVO** stick and no head tracking or VR.

---

## How to Use This Program

- **Cadence:** 2–3 sessions per week, **30–50 minutes** each.
- **Total Runway:** Roughly **4–5 weeks** from first supersonic takeoff to full combat campaigns.
- **Goal:** Get straight into exhilarating Mach 2+ BVR intercepts using your already-installed missions and training pack—without drowning in dry checklists.

> [!NOTE]
> **Detected Assets & Maps on This PC:**
> - **Maps Owned:** **Caucasus**, **Mariana Islands**, **Persian Gulf**, and **Syria** *(no **NTTR / Nevada**)*.
> - **Training Pack Installed:** All **16 N22YF F-15C Training** missions are already in `Saved Games\DCS\Missions\F-15C Training (by N22YF)\` (launch via **Mission → `F-15C Training (by N22YF)`**).
> - **Built-In Campaign Ready:** **Bear Trap** (Caucasus, 14+ missions) ships free with the F-15C.
> - **Paid Campaign Match:** **F-15C: The Georgian War** (Caucasus) runs on a map you own; *Aggressors BFM* requires NTTR.

---

## The Fun Rules

1. **Skip Cold Starts Early:** Always start **Hot** or in the **Air** for training and quick intercepts. Cold starts take 60 seconds in Flaming Cliffs—save them for Session 6 or whenever you feel like taxiing.
2. **Use the 5 / 20 / 15 Session Structure:**
   - **5 min** warm-up (quick climb, AP toggle, radar sweep).
   - **20 min** practicing *one* new skill.
   - **10–15 min** **payoff**—always end every session splashing at least one bandit.
3. **Train With Safety Nets Early:** In **DCS Options → Gameplay**, turn on **Immortal**, **Unlimited Weapons**, and **Labels** (Dot or Abbreviated) while building radar muscle memory. Peel them off one by one in Session 7.
4. **Skip Boring Transit:** Use **Active Pause** when reading the kneeboard or studying the VSD, and **Time Acceleration** (`LCtrl + Z` to speed up, `LShift + Z` to return to normal) for long intercepts.
5. **Reward Yourself With Replays:** After a clean Fox-3 splash, hit **F6** (weapon cam) or save the track to watch your missile pull 30 G into a target.
6. **Quit While It's Fun:** End right after a winning intercept—never grind through fatigue.

---

## Why the F-15C Fits Your Hardware

Your setup (documented in the [F-15C Setup Guide](README.md)) directly informs how to fly well:

- **Springless Dry-Clutch Stick + CAS Auto-Trim:** The Eagle's Control Augmentation System automatically maintains 1G pitch trim as speed changes—far easier than constantly re-trimming Russian FC aircraft. Combined with this profile's **`6%` deadzone** and **`22` curvature** neutral pocket, it settles smoothly near center without touching your `0`/`0` helicopter curves.
- **No Head Tracking / No VR → BVR First:** Close-in visual dogfighting relies heavily on looking over your shoulder. The F-15C lets you win the fight **heads-forward** at 20–40 NM using the AN/APG-63 radar, TWS multi-target tracking, and fire-and-forget AIM-120C AMRAAMs.
- **Hands-Free Autopilot Habit:** Use **`Rapid-Fire Up` (`AP: Att Hold`) → `Rapid-Fire Down` (`AP: Alt Hold`)** whenever you want to focus on the radar or check the kneeboard (`RShift + K`).
- **Base-Wheel Throttle & Airbrake:** The base lever (`JOY_Z`) is great for cruising at MIL power or kicking in afterburner. Use **`F1` (`Airbrake`)** aggressively on approach and in close-in overshoots.

---

## Program Roadmap

```mermaid
flowchart LR
    P0["Phase 0: 15-Min Shakedown"] --> P1["Phase 1: BVR Core (Sessions 1-4)"]
    P1 --> P2["Phase 2: Close-In & Airfield (Sessions 5-7)"]
    P2 --> P3["Phase 3: Bear Trap & Georgian War"]
```

---

## Phase 0: 15-Min One-Time Shakedown

Do this once to verify every axis and switch feels right before fighting.

- **Setup:** Launch **Instant Action → F-15C → Caucasus → Free Flight**.
- **Check List:**
  1. Confirm `VKBsim Gladiator EVO R` profile is active in **Options → Controls → F-15C**.
  2. Test **`JOY_Z` (Center Base Lever)**: pushing forward should increase RPM/Afterburner. If it feels backwards, check **Invert** on `Thrust` in Axis Tune.
  3. Toggle **Controls Indicator (`RCtrl + Enter`)** and gently nudge the stick around center to feel the `6%` neutral pocket.
  4. Level the wings and test **`Rapid-Fire Up` (`AP: Att Hold`)** → **`Rapid-Fire Down` (`AP: Alt Hold`)** → **`Rapid-Fire Up`** again (or `LAlt + 9`) to disengage.
  5. Open the **Kneeboard (`RShift + K`)** and flip pages (`[` / `]`) to verify your VKB F-15C diagram is ready in-cockpit.

---

## Phase 1: BVR Core (Sessions 1–4 — Fastest Fun Without TrackIR)

### Session 1: Supersonic Feel & First Kills
- **Goal:** Feel the Eagle's acceleration, energy, and fire your first radar-guided missile.
- **Warmup (5 min):** `F-15C Training 01 Introduction & Basic Controls.miz` or Caucasus **Free Flight** (test climb in burner, level off, engage AP, tap `F1` Airbrake).
- **Payoff (25 min):** Launch **Instant Action → Caucasus → Bomber Intercept**. Large, slow bombers give crisp radar returns—lock them with `A3 Push` and fire AIM-120s (`A2 Red Button`) or close in for a 20mm gun burst (`Trigger Stage 2`).
- **Done When:** You score 2+ bomber splashes and feel comfortable leveling off on AP.

### Session 2: Radar Mastery (Elevation, Range, RWS & Lock)
- **Goal:** Find and lock bandits at any altitude without relying on lucky spawns.
- **Main Drill:** Fly **`F-15C Training 10 Beyond Visual Range Radar Modes.miz`**.
  - Practice **`A4 Up/Down`** (antenna elevation — watch the min/max altitude numbers next to the TDC cursor!).
  - Roll **`En1`** (VSD display range `-` / `+`).
  - Slew **`A3`** onto contacts and press **`A3 Push`** to lock (`STT`).
  - Press **`A4 Left`** to unlock and return to search.
- **Payoff:** **Instant Action → Caucasus → 1 vs 1 Beyond Visual Range**.
- **Done When:** You can adjust elevation to find a contact, lock it cleanly, and break lock back to search without looking down at the keyboard.

### Session 3: Fox-3 AMRAAMs & Multi-Target TWS Ripples
- **Goal:** Launch two AIM-120Cs at two separate bandits in one pass.
- **Main Drill:** Fly **`F-15C Training 11 Beyond Visual Range Missiles.miz`**.
  - Toggle **`A4 Right`** to switch **RWS ↔ TWS** (Track While Scan).
  - Understand **Rmax** (max range), **Rtr** (no-escape range), and **Pitbull / Active** countdown (`T` → `M` on HUD).
  - Practice gentle **cranking** (offset 30–50° to one side after launch while keeping the bandit inside radar gimbal limits).
- **Payoff:** **Instant Action → Caucasus → 2 vs 2 Beyond Visual Range**. Ripple two AIM-120Cs in TWS and switch to **F6** weapon cam after the second launch.
- **Done When:** You guide and splash 2 targets in a single TWS engagement.

### Session 4: RWR, Chaff, Notching & BVR Tactics
- **Goal:** Defeat incoming enemy missiles instead of trading kills.
- **Main Drill:** Fly **`F-15C Training 08 RWR & Countermeasures.miz`** followed by **`F-15C Training 12 Basic BVR Tactics.miz`**.
  - Turn on **ECM (`E`)** when approaching threat rings.
  - Watch the TEWS/RWR scope for launch warnings, turn 90° (**beam/notch**), drop altitude if needed, and pop **Chaff (`B1`)**.
  - Combine with **F-pole cranking** after your own AMRAAM shot.
- **Payoff:** Fly **`F-15C Training 13 Intercept (Practice Mission).miz`** or **Instant Action → Caucasus → Fighter Intercept**.
- **Done When:** You defeat at least one inbound radar missile and win the intercept alive.

---

## Phase 2: Close-In Survival & Airfield Ops (Sessions 5–7)

### Session 5: CAC Auto-Lock (Vert/Bore), Sidewinders & 20mm Vulcan
- **Goal:** Handle bandits that survive the BVR merge.
- **Main Drill:** Fly **`F-15C Training 14 Close Combat Radar & Missiles.miz`** and **`15 Aerial Gunnery.miz`**.
  - Use **`C1 Right`** (**CAC Vertical Scan**) and **`C1 Left`** (**CAC Bore**) to auto-lock anything straight ahead on the HUD.
  - Cycle to **AIM-9** (`A4 Push`), listen for the growl, launch with **`A2`**, and dispense **Flares (`C1 Down`)** defensively.
  - Press **`C1 Push`** for the **Gun Funnel** and pull **`Trigger Stage 2`** for crisp bursts.
  - *No-TrackIR Tips:* Fight **high-speed energy** passes rather than slow turning duels. If you lose sight briefly, center your view (`D1`) or tap optional **`NumDel`** (padlock) to track the nearest bandit.
- **Payoff:** **Instant Action → Caucasus → Helo Hunter** or **Syria → A-A Easy Mission**.
- **Done When:** You bag at least one kill with an AIM-9 and one with the 20mm Vulcan.

### Session 6: Clean Takeoffs, Airbrake Energy & Visual Landings
- **Goal:** Bring the jet home intact and greased onto the centerline.
- **Main Drill:** Fly **`F-15C Training 03A Cold Start, Taxi, & Takeoff (Basics).miz`** *(or Instant Action `Takeoff`)* and **`F-15C Training 05 Visual Landing.miz`**.
  - Use **`1`** (Nav/ILS mode), **`F1` (`Airbrake`)**, **`F2` (`Flaps`)**, and **`F3` (`Landing Gear`)**.
  - Fly the **20–22 unit AoA bracket** on the HUD down final.
  - Pop **`RCtrl + Enter`** if helpful for a smooth springless flare; hold **`W`** (Wheel Brake) and **`S`** (NWS) after touchdown.
- **Payoff:** **Instant Action → Persian Gulf → Takeoff from Al Dhafra** + **Landing at Dubai**.
- **Done When:** You complete a clean takeoff, circuit, and rollout without bouncing or running off the runway.

### Session 7: Full Combat Sortie (Safety Nets OFF)
- **Goal:** Fly start-to-finish with **Immortal** and **Unlimited Weapons** turned **OFF**.
- **Mission Picks:**
  - **Single → Caucasus → Clean Sweep** or **Strike Escort**, *or*
  - **Instant Action → Persian Gulf → 2 vs 2 Beyond Visual Range**.
- **Done When:** You take off, splash bandits using BVR + CAC as needed, manage fuel/countermeasures, and land safely.

---

## Phase 3: Campaigns & Endless Replayability

### 1. Built-In Free Campaign: **Bear Trap** (Already Installed)
- Available right inside **DCS → Campaign → F-15C → Bear Trap** (Caucasus).
- 14+ narrative missions ramping smoothly from intercepts to full air-superiority sweeps.

### 2. Best Paid Campaign: **F-15C: The Georgian War** (Requires Caucasus — Owned)
- Crafted by **Baltic Dragon** with rich voiceovers, detailed briefings, and authentic USAF pacing across the Caucasus map you already own.
- *(Note: **F-15C Aggressors BFM** requires the NTTR/Nevada map, which you do not currently own.)*

### 3. Endless Quick Sorties: **Briefing Room** or **Pretense**
- **[Briefing Room](https://akaagar.itch.io/briefing-room-for-dcs)** (free): Generate a custom 15-minute BVR intercept on Caucasus, Syria, or Persian Gulf in 30 seconds.
- **Pretense** (free dynamic campaign): Pick up CAP sorties around the front line whenever you want open-ended action.

---

## Curated Resources

| Resource | Best Used For | Location / Link |
| :--- | :--- | :--- |
| **Official DCS F-15C Flight Manual** | Lookup reference for VSD symbology, radar modes, and TEWS/RWR | `D:\SteamLibrary\steamapps\common\DCSWorld\Mods\aircraft\F-15C\Doc\F-15C DCS Flaming Cliffs Flight Manual EN.pdf` |
| **N22YF F-15C Training Pack (16 Missions)** | Hands-on interactive missions for every phase | `Saved Games\DCS\Missions\F-15C Training (by N22YF)\` |
| **Growling Sidewinder (YouTube)** | BVR tactics, notching, cranking, and AIM-120C timelines | [youtube.com/@GrowlingSidewinder](https://www.youtube.com/@GrowlingSidewinder) |
| **RedKite / Grim Reapers (YouTube)** | Quick 5-minute radar & weapon button refreshers | [youtube.com/@RedKite](https://www.youtube.com/@RedKite) · [youtube.com/@GrimReapers](https://www.youtube.com/@GrimReapers) |
| **Your VKB F-15C Diagram** | Stick cheat sheet (also on your F-15C Kneeboard) | [Setup Guide](README.md) · [PNG Diagram](diagrams/f-15c_diagram.png) |

---

## Progress Log

| Date | Session | What Clicked | Parking-Lot Questions | Fun (1–5) |
| :--- | :--- | :--- | :--- | :---: |
| | Phase 0 (Shakedown) | | | |
| | Session 1 (Bomber Intercept) | | | |
| | Session 2 (Radar Mastery) | | | |
| | Session 3 (TWS & AMRAAMs) | | | |
| | Session 4 (RWR & Notching) | | | |
| | Session 5 (CAC & Gun) | | | |
| | Session 6 (Takeoff & Land) | | | |
| | Session 7 (Full Sortie, Nets OFF) | | | |
| | Bear Trap Campaign | | | |
