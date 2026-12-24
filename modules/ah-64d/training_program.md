# DCS AH-64D Apache — Fun-First Learning Program

A practical, time-boxed progression plan for learning both the **Copilot/Gunner (CP/G)** and **Pilot (PLT)** seats of the AH-64D with **George AI**, tailored to a single springless VKB Gladiator NXT EVO stick without head tracking or VR.

---

## How to Use This Program

- **Cadence:** 2–3 sessions per week, **30–60 minutes** each.
- **Total Runway:** Roughly **6–8 weeks** from your first custom sandbox sortie to flying full combat missions and campaigns.
- **Seat Philosophy:** You don't have to pick one seat forever. This program interleaves **Track A (Gunner / Front Seat)** and **Track B (Pilot / Back Seat)** so you get quick combat gratification early while steadily building helicopter stick-and-rudder skills.

> [!NOTE]
> **Assumptions & Your Detected Setup:**
> - **Maps Owned:** **Caucasus**, **Mariana Islands**, **Persian Gulf**, and **Syria** (no **NTTR / Nevada**).
> - Your Range sandbox (`AH64D_Sandbox_Range.miz`) is already copied to `Saved Games\DCS\Missions\` from the built-in **Caucasus** Kobuleti Live Fire Range.
> - **Outpost**, **The Four Horsemen** (Syria), and **MAD AH-64D** (Persian Gulf) all run on maps you already own. *Taming the Dragon* requires purchasing NTTR.
> - Adjust pacing freely—repeat any session that feels shaky, or skip ahead once a skill clicks.

---

## The Fun Rules

DCS stops feeling like homework when you protect your limited play time:

1. **Skip Cold Starts:** Always use **Hot Start** (on ramp/runway) or **Air Start** in training and sandbox sorties. Save the 10-minute startup flow for when you actually feel like doing it.
2. **Use the 5 / 20 / 15 Session Structure:**
   - **5 min** warm-up (quick hover or TADS slew check).
   - **20 min** practicing *one* new skill.
   - **10–15 min** **payoff**—always end every session by blowing something up.
3. **Train With Safety Nets Early:** In **DCS Options → Gameplay**, turn on **Immortal**, **Unlimited Weapons**, **Unlimited Fuel**, and **Labels** (Dot or Abbreviated) while learning systems, and set **Birds** to `0` (bird strikes just end helicopter sorties). Turn the safety nets off one by one once muscle memory is set.
4. **Skip Boring Transit:** Use **Active Pause** when reading a page or setting up a weapon, and **Time Acceleration** (`LCtrl + Z` to speed up, `LShift + Z` to return to normal; check **Controls → General** if unbound) for long flights.
5. **Keep a "Parking Lot" List:** When a confusing MFD page or acronym pops up mid-flight, jot it down in the [Progress Log](#progress-log) below instead of alt-tabbing for 20 minutes.
6. **Quit While It's Still Fun:** End the session right after a satisfying pass or missile ripple—never grind until you're frustrated.
7. **Prep Off-Clock:** Watch a 10-minute tutorial video *before* you sit down to fly (lunch break, commute), not while sitting in the cockpit with engines running.
8. **Reward Yourself With Replays:** Save the track after a good sortie, then watch your kills from **F2** (external) or **F6** (weapon cam).
9. **Add Instant Immersion:** Set your sandbox to dusk or dawn so you get to use **FLIR**, give each sortie a 1-sentence story (e.g., *"ambush the armored column before it crosses the bridge"*), and graduate to voiced campaigns as soon as you know the basics.

---

## Your Setup, Your Constraints

Your hardware profile (documented in [the AH-64D Pilot Guide](README.md) and [the Springless Helicopter Guide](../../docs/vkb_springless_helicopter_guide.md)) shapes the smartest way to learn:

- **No Head Tracking / No VR (A1 Ministick View):**
  - **The Front Seat (CP/G) is your easiest path to immediate fun.** Aiming the TADS and firing Hellfires uses the TEDAC handgrips (mapped to your stick axes/buttons) rather than turning your head.
  - **In the Back Seat (PLT),** the 30 mm M230 gun and IHADSS helmet sight follow your cockpit camera—which is clunky to aim smoothly with an 8-way ministick. Let **George AI** run the gun when you're in the back seat, and focus on flying **Hydra 70 rockets** yourself (aimed by pointing the helicopter's nose).
- **Single Stick + Base-Wheel Collective + Twist Rudder:**
  - Hovering with a short-throw twist axis (`JOY_RZ`) and a base wheel (`JOY_Z`) takes more finesse than full-size pedals and a long collective lever.
  - Lean heavily on **Position/Attitude Hold (`A3 Left`)** and **Altitude Hold (`A3 Right`)**, and use the springless cyclic trim technique: set the attitude, blip **Force Trim Release (`A3 Up`)**, and relax your hand.
- **Quick Reference Tools Already in This Repo:**
  - **Kneeboard Diagrams:** Synced via `scripts/deploy_to_dcs.ps1` from [`ah-64d_plt_diagram.png`](diagrams/ah-64d_plt_diagram.png) and [`ah-64d_cpg_diagram.png`](diagrams/ah-64d_cpg_diagram.png). Open the kneeboard in-cockpit (`RShift + K` by default; check **Controls → Kneeboard**) whenever you forget a hat switch.
  - **iPad / Tablet Companion:** Optional live kneeboard and button deck in [`companion/`](../../companion/start_companion.ps1).
- **Optional Future Upgrade:** If you ever want one hardware upgrade that transforms back-seat flying, **head tracking** (TrackIR, Tobii Eye Tracker 5, or a free webcam setup using OpenTrack + AITrack) unlocks natural IHADSS gun aiming and effortless hover peripheral vision. Completely optional—this entire program works without it.

---

## Program Roadmap

```mermaid
flowchart LR
    P0["Phase 0: One-Time Setup & Sandbox"] --> TA["Track A: Gunner (CP/G)"]
    P0 --> TB["Track B: Pilot (PLT)"]
    TA --> P2["Phase 2: Sandbox Mini-Missions"]
    TB --> P2
    P2 --> P3["Phase 3: Voiced & Dynamic Campaigns"]
    P3 --> P4["Phase 4: Multi-Crew Co-op"]
```

---

## Phase 0: One-Time Setup (1 Session, ~30 Min)

Do this once so every future session launches in under 60 seconds.

### 1. Check Controls & the CPG Bind Gap
Your VKB profiles already map core Pilot, CP/G, and George AI controls. Before flying Track A, check two things in **DCS Options → Controls**:
- **George AI Menu in Both Seats:** Confirm **C1 Push** (`George AI - Show/Hide`), **C1 Up/Down/Left/Right**, and **F3** (`George AI - Multifunctional Input (Center)`) respond in both **AH-64D Pilot** and **AH-64D CP/G** (and **AH-64D AI Menu**).
- **CP/G Stick Gap (Important):** Your current CP/G stick profile ([`VKB_Gladiator_EVO_R_AH64D_CPG_Profile.diff.lua`](profiles/VKB_Gladiator_EVO_R_AH64D_CPG_Profile.diff.lua)) maps TADS slew, MAN TRK, Laser, Fire, AutoTrack, FLIR/TV, WAS, and Sight TADS—**but does not map TADS FOV (Wide/Medium/Narrow/Zoom) or Sight Select FCR/HMD to the stick**. Those currently live on your CP/G keyboard profile ([`Keyboard_AH64D_CPG_Profile.diff.lua`](profiles/Keyboard_AH64D_CPG_Profile.diff.lua)):
  - **TADS FOV:** `E` (Wide), `M` (Medium), `N` (Narrow), `Z` (Zoom)
  - **Sight Select:** `RShift+T` (TADS), `RShift+F` (FCR), `RShift+H` (HMD) *(plain `T` = TV, `F` = FLIR, `H` = WAS Missile)*
  - **Other handy CP/G keyboard backups:** `LShift+I` (IAT), `RShift+S` (Sight Slave), `P` (FLIR polarity)
  - Either keep those keys handy with your left hand while using the stick, or inspect **Controls → AH-64D CP/G → TEDAC** if you later decide to double-map them.
- **Springless Cyclic Check:** Verify **Options → Special → AH-64D → Cyclic Trimming Method** is set to **Joystick Without Springs and FFB**.

### 2. Your Range Sandbox (Ready-Made) + Ambush/Hot Variants (Build Before A3)

**Already ready (`AH64D_Sandbox_Range.miz`):** Copied from DCS's built-in **Kobuleti Live Fire Range** (`AH-64D_IA_CAUC_Range.miz`) into `Saved Games\DCS\Missions\`. Launch it from the main menu via **Mission → `AH64D_Sandbox_Range.miz`**:
- **Start:** Hot start at Kobuleti AB, evening lighting (`17:20`), with an embedded kneeboard range graphic.
- **Pre-loaded Loadout (Hover-Friendly):** `8× AGM-114K` Hellfires, `2× M261` (`38× M151` 6PD rockets), `30%` 30 mm gun (~360 rds), and `~40%` fuel (`570 kg`), with the **FCR removed until Session A4** for comfortable OGE hover torque margin (click **Cancel** on the initial rearm popup unless you want to swap weapons).
- **Targets:** Armor and bunkers (Hellfires), unarmored area targets (rockets), light targets (30 mm gun), an SA-6 site (SEAD), and ships offshore.
- **Moving Targets:** Request moving armored targets anytime via the **Range Control** radio menu.

**Later (before Session A3), build the Ambush and Hot variants (~15 Min):**
Open your copied `AH64D_Sandbox_Range.miz` (or a new Caucasus mission) in the **Mission Editor**:
1. **Player Helicopter:** Keep the hot start (or make an air-start copy at ~300 ft AGL / 60 kt) with `8× AGM-114K` (or `4× K` + `4× L` later) + `2× M151 Hydra` rocket pods.
2. **Add / Adjust Target Groups (5–8 km ahead):**
   - **Moving Column:** 3–4 T-72/BMP vehicles driving slowly (~15 kt) along a road.
   - **Threat Group (Optional Toggle):** 1 ZSU-23-4 Shilka or Strela/MANPADS tucked near trees (use **Late Activation** or delete/re-add to toggle threats on/off).
3. **Variants:**
   - `AH64D_Sandbox_Range.miz` — **Already done** (Kobuleti Live Fire Range copy).
   - `AH64D_Sandbox_Ambush.miz` — Save with dusk/dawn lighting for FLIR practice, moving column + ridge cover.
   - `AH64D_Sandbox_Hot.miz` — Save with the threat group active and normal damage settings.

> [!TIP]
> **Zero-Effort Alternative:** If you don't want to open the Mission Editor right away, DCS includes built-in **Instant Action** missions for the AH-64D (free flight, gunnery ranges, and combat hot starts). Use those whenever you just want to shoot things for 20 minutes.

---

## Phase 1 — Track A: Gunner (Front Seat, George Flies)

Start here for the quickest payoff without head tracking. Jump into the front seat (`2` key by default; check **Controls → General → Seat**).

### Session A1: Eyes On (TADS, Sensors & Laser Range)
- **Goal:** Find, zoom, track, and range targets using the TEDAC without touching the flight controls.
- **Before You Fly:** Skim *TADS / TEDAC* in [Chuck's AH-64D Guide](https://chucksguides.com/aircraft/dcs/ah-64d/) or watch a short TADS overview on [CasmoTV](https://www.youtube.com/@CasmoTV) / [Eagle Dynamics](https://www.youtube.com/@EagleDynamics).
- **Official Training Match:** Look for the newer "START HERE" CP/G / TEDAC interactive mission in **Training → AH-64D** if available in your build.
- **Setup:** `AH64D_Sandbox_Range.miz` (or hover with George holding position). Switch to CP/G seat (`2`), open George (`C1 Push`), command hover/hold.
- **Do:**
  1. Select **TADS** as sight (`Sight: TADS` on stick or `RShift+T` on keyboard).
  2. Toggle **FLIR / TV** on your stick (`F` / `T` on keyboard) and practice stepping FOV (`E / M / N / Z` on keyboard).
  3. Slew onto a truck with **MAN TRK** (or TADS Slew hat), engage **AutoTrack (IAT)** (stick, or `LShift+I` on keyboard), and fire the **LRFD laser** (first/second detent) to get a solid range readout.
- **Payoff:** Select **WAS: Gun (30mm)** and chew up the static truck group from ~1.5–2 km using your newly lased range solution.
- **Done When:** You can smoothly switch FLIR/TV, step FOV, lock IAT on a truck, lase it, and burst-fire the 30 mm without losing sight picture.

### Session A2: Laser Hellfires (AGM-114K LOBL)
- **Goal:** Employ semi-active laser Hellfires cleanly against stationary and moving armor.
- **Before You Fly:** Review *AGM-114K SAL Hellfire* in [Chuck's AH-64D Guide](https://chucksguides.com/aircraft/dcs/ah-64d/).
- **Official Training Match:** Use the official **Hellfire / CPG** training mission if you haven't finished it yet.
- **Setup:** `AH64D_Sandbox_Range.miz`, `8× AGM-114K` loadout.
- **Do:**
  1. **WAS: Hellfire** (`A4 Right` on stick or `H` on keyboard). Confirm laser code/channel matches on WPN → MSL.
  2. Slew TADS onto a vehicle, engage IAT, fire **LRFD** to acquire **LOBL** (solid missile constraint box).
  3. Squeeze **Fire Weapon** and **keep lasing** continuously until impact.
- **Payoff:** Switch to the moving T-72/BMP column and knock out 3–4 moving vehicles in a row. Watch the last shot in **F6** weapon cam.
- **Done When:** You score 4 consecutive Hellfire hits, including at least 2 on moving targets.

### Session A3: George as Your Pilot
- **Goal:** Command the helicopter entirely from the front seat—orbiting, cruising to waypoints, and peeking over ridgelines.
- **Before You Fly:** Read the *George AI Pilot* section of [Chuck's AH-64D Guide](https://chucksguides.com/aircraft/dcs/ah-64d/) (George's menu expands with tactical flight modes like cruise, hover, orbit, and combat masking).
- **Setup:** `AH64D_Sandbox_Ambush.miz` (dusk lighting).
- **Do:**
  1. From the CP/G seat, toggle the **George AI** overlay (`C1 Push`) and practice commanding heading/course, airspeed, and altitude.
  2. Fly behind a ridge/tree line ~4–6 km from the convoy, command George to **Hover / Battle Position**, then pop up just high enough to clear obstacles (`Altitude +` in the George menu).
  3. Acquire targets in FLIR, lase, launch a pair of Hellfires, and command George back down behind cover (**Mask / Altitude -**).
- **Payoff:** Ambush the entire moving column from behind cover without ever switching back to the Pilot seat.
- **Done When:** You can move between two firing positions, unmask, kill two targets, and remask smoothly using only George AI pilot commands.

### Session A4: Fire Control Radar (FCR) & Radar Hellfires (AGM-114L)
- **Goal:** Scan a sector with the Longbow radar and fire-and-forget ripple multiple targets in seconds.
- **Before You Fly:** Watch [Eagle Dynamics](https://www.youtube.com/@EagleDynamics) FCR / AGM-114L tutorials or check *FCR & AGM-114L* in [Chuck's AH-64D Guide](https://chucksguides.com/aircraft/dcs/ah-64d/).
- **Setup:** Load `AGM-114L` missiles with the Longbow FCR mounted (`AH64D_Sandbox_Ambush.miz`).
- **Do:**
  1. Switch sight to **FCR** (`RShift+F` on keyboard; see [Phase 0](#1-check-controls--the-cpg-bind-gap)).
  2. Trigger a radar scan, cycle prioritized ground targets (`NXT`), and confirm LOBL/LOAL cues for the `L` missiles.
  3. Launch 2–4 **AGM-114L** missiles in rapid succession on different prioritized targets—no continuous lasing required.
- **Payoff:** Wipe out an entire armored column in under 60 seconds and immediately mask back behind terrain.
- **Done When:** You hit 3+ distinct vehicles in one salvo using FCR target handoff without lasing.

---

## Phase 1 — Track B: Pilot (Back Seat, George Guns)

You can interleave these with Track A (see the [Suggested Schedule](#suggested-schedule) below) so flying never feels like an endless hover chore.

### Session B1: Hover Lab & Springless Trim
- **Goal:** Lift into a stable 10 ft hover, feel how your springless cyclic + twist rudder interact, and engage Position/Altitude Hold.
- **Before You Fly:** Re-read [Sections 3 & 4 of your Pilot Guide](README.md#3-flying-with-a-springless-cyclic) and watch a hover technique clip on [CasmoTV](https://www.youtube.com/@CasmoTV).
- **Setup:** `AH64D_Sandbox_Range.miz`, hot start on ramp/runway.
- **Do:**
  1. Confirm **Tail Wheel Lock (`F1`)** is locked before lifting. Switch IHADSS to **Hover/Bob-Up** (`Rapid-Fire Down`).
  2. Raise **Collective (`JOY_Z`)** smoothly while feeding small left-pedal twist (`JOY_RZ`) as torque builds. Pick a distant horizon reference—do not stare at the ground directly beneath the nose.
  3. Stabilize at 10–20 ft, blip **Force Trim Release (`A3 Up`)**, and test engaging **Position/Attitude Hold (`A3 Left`)** and **Altitude Hold (`A3 Right`)**, then disengage (`A3 Down`).
- **Payoff:** Once steady in a hover 2–3 km from the range, tell George (`C1`) to scan and fire 30 mm/Hellfires at the static trucks while you hold the hover steady.
- **Done When:** You can pick up into a 15 ft hover, engage holds cleanly, let George engage a target, and set back down without bouncing.

### Session B2: Transition, Cruise & Approach to Land
- **Goal:** Fly smoothly through Effective Translational Lift (ETL), cruise with holds, and return to a controlled landing.
- **Before You Fly:** Review *Flight & Landing* in [Chuck's AH-64D Guide](https://chucksguides.com/aircraft/dcs/ah-64d/).
- **Setup:** `AH64D_Sandbox_Range.miz`.
- **Do:**
  1. Transition forward out of hover, feeling the extra lift through ~16–24 kt (ETL), and flip IHADSS to **Transition/Cruise (`Rapid-Fire Up`)**.
  2. Accelerate to ~100–120 kt, blip **Force Trim (`A3 Up`)**, and engage **Attitude Hold (`A3 Left`)** + **Altitude Hold (`A3 Right`)**.
  3. Fly a wide circuit around the target area, slow smoothly back down to a hover/running landing (keep tail wheel locked for running landings; unlock `F1` only for ground taxiing).
- **Payoff:** During the downwind leg of your circuit, have George engage targets of opportunity with the 30 mm while you fly a smooth orbit.
- **Done When:** You complete a full takeoff → cruise → orbit → controlled landing without crashing or spinning on touchdown.

### Session B3: Commanding George as Your Gunner
- **Goal:** Run a fast, fluid pilot-led attack using your `C1` hat and `F3` consent button while keeping your hands on the stick.
- **Before You Fly:** Review [Section 5 of your Pilot Guide](README.md#5-george-ai-copilotgunner-guide-c1-hat--f3).
- **Setup:** `AH64D_Sandbox_Ambush.miz` (back seat, hot or air start).
- **Do:**
  1. Point the helicopter's nose toward the convoy, open George (`C1 Push`), and tell him to search/de-slaved scan in your forward sector.
  2. Use **C1 Up/Down** to pick targets from his detected list, **C1 Left/Right** to set weapon (Hellfire vs. Gun) and ROE, and **F3** to authorize/consent fire.
  3. Practice telling George **Weapons Free** for fast cleanup of soft targets vs. **Hold Fire / Consent** for high-value armor.
- **Payoff:** Orbit the ambush valley at 40–60 kt and wipe out the moving column using only `C1` + `F3` while flying.
- **Done When:** You can direct George onto 4 targets in a single orbit without taking your hand off the cyclic.

### Session B4: Pilot Rockets (Co-op With George)
- **Goal:** Fly rocket runs yourself while letting George handle precision Hellfires/gun—bypassing the lack of head tracking for aiming.
- **Before You Fly:** Check *Pilot Rockets (Cooperative / Nose Aiming)* in [Chuck's AH-64D Guide](https://chucksguides.com/aircraft/dcs/ah-64d/).
- **Setup:** `AH64D_Sandbox_Range.miz` with `2× M151 Hydra` pods.
- **Do:**
  1. Select **WAS: Rockets (`A4 Left`)** from the back seat.
  2. Line up on the static truck park from ~2–3 km at 60–80 kt, place the rocket steering cursor over the target area by pointing the helicopter nose, and squeeze **Trigger Stage 2 (`JOY_BTN2`)** for a short salvo.
  3. Pull off smoothly and re-trim.
- **Payoff:** Soften up the truck park with a rocket ripple, then pull up into a stand-off orbit and let George clean up survivors with the 30 mm.
- **Done When:** You land rocket salvos consistently on target from a diving/shallow-cruise pass.

### Session B5: Terrain Flight (NOE) & Pop-Up Attacks
- **Goal:** Survive with threats turned ON by flying Nap-of-the-Earth (NOE) and popping up just long enough to shoot.
- **Before You Fly:** Watch a terrain masking / tactical Apache video on [CasmoTV](https://www.youtube.com/@CasmoTV).
- **Setup:** `AH64D_Sandbox_Hot.miz` (ZSU-23-4 / MANPADS threat enabled; turn off **Immortal** if you're ready for stakes).
- **Do:**
  1. Approach the target valley below ridgelines and tree tops (50–100 ft AGL), managing speed and Collective smoothly.
  2. Pop up behind a ridge, blip trim + hold, let George acquire the threat (prioritize the ZSU/SAM first!) and fire a Hellfire, then immediately drop collective and mask behind terrain.
  3. Use **CMWS Flare Dispense (`B1` side button)** if you draw IR/AAA attention.
- **Payoff:** Neutralize the air defense threat first, then sweep the rest of the convoy with rockets and gun.
- **Done When:** You destroy the threat + convoy and RTB intact with **Immortal** off.

---

## Suggested Schedule (Interleaved for Maximum Fun)

Alternate Front Seat (fast wins, systems) and Back Seat (flying skills) over ~5–6 weeks at 2–3 sessions/week:

| Week | Session 1 | Session 2 |
| :---: | :--- | :--- |
| **1** | **Phase 0:** Setup check + build Sandbox | **A1:** Eyes On & 30 mm gun trucks |
| **2** | **A2:** Laser Hellfires vs. moving column | **B1:** Hover Lab + George shoots from your hover |
| **3** | **A3:** George pilots your ridge ambush | **B2:** Transition, cruise & landing circuit |
| **4** | **A4:** Longbow FCR + AGM-114L ripple | **B3:** Commanding George CPG (`C1` / `F3`) |
| **5** | **B4:** Pilot Hydra rocket runs | **B5:** NOE Terrain Flight & "Hot" Sandbox |
| **6+** | **Phase 2:** Full Mini-Missions (both seats) | **Phase 3:** First Campaign / Pretense sortie |

---

## Phase 2: Sandbox Mini-Missions (2–3 Sessions)

Before jumping into full campaigns, run 2–3 start-to-finish "mini-missions" in `AH64D_Sandbox_Ambush.miz` / `AH64D_Sandbox_Hot.miz` (or DCS **Instant Action** missions) with **Immortal** and **Unlimited Weapons** turned **OFF**:

- **Sortie 1 (Gunner Focus):** Hot start → take off from back seat → fly NOE to a Battle Position → switch to front seat (`2`), tell George to hold hover, clear the convoy with Hellfires/FCR → switch back to Pilot (`1`) and fly home to land.
- **Sortie 2 (Pilot Focus):** Fly the entire sortie from the back seat—NOE ingress, `C1`/`F3` George Hellfire strikes on air defenses, then dive in with Hydra rockets + George's 30 mm for cleanup, then RTB.
- **Sortie 3 (Night / Dusk Raid):** Set time to dusk/night, use **FLIR**, and repeat Sortie 1 or 2.
- **Built-In Instant Action Payoff Missions** *(display names in the DCS menu may differ slightly; from `Mods\aircraft\AH-64D\Missions\Quickstart`)*: **Caucasus** `Dawn Defense`, `Ghost_FARP`, `Herc Down`, `Tbilisi Guard`; **Syria** `Desert Rumble`, `Longshot`; **Mariana Islands** `Dawn Invasion`.

---

## Phase 3: Campaigns (Where Immersion Peaks)

Once Phase 2 feels comfortable, pick **one** path based on the maps you own:

### 1. Best Structured Learning + Immersion: *Taming the Dragon* (Paid — Requires NTTR / Nevada)
- Built by **Baltic Dragon** in collaboration with former Apache pilot **CasmoTV**, styled like *Iron Flag*.
- Fully voiced interactive training campaign from the **Pilot (back) seat** covering hover, navigation, weapons, and radar in realistic bite-sized sorties.
- If you own or want the **Nevada Test and Training Range (NTTR)** map, this is the single best bridge from basics to mastery without feeling like a dry tutorial *(you don't currently own NTTR)*.

### 2. Narrative Combat Campaigns (Paid — Map-Specific, playable with maps you own)
Browse the [DCS Campaigns Store](https://www.digitalcombatsimulator.com/en/shop/campaigns/) and filter by **AH-64D**:
- **The Four Horsemen** *(Fight's On Simulations — Requires **Syria**)*: 12 narrative missions flying UK Army Air Corps operations. Great pacing and atmosphere.
- **Outpost Campaign** *(Stone Sky — Requires **Syria**)*: 15 missions focused on counter-insurgency, convoy escort, JTAC coordination, and lower-intensity threats—very friendly for solo + George AI pacing.
- **MAD AH-64D Campaign** *(Stone Sky — Requires **Persian Gulf**)*: 12-mission special-operations storyline with co-op support.

### 3. Free Dynamic Sandbox: *Pretense* (User Files — Free)
- Created by **dzsekeb**, **Pretense** turns a full map (available in Caucasus/Syria variants via [DCS User Files](https://www.digitalcombatsimulator.com/en/files/filter/user-is-dzsekeb/apply/) and documented at [GoldJohnKing/pretense](https://github.com/GoldJohnKing/pretense)) into a persistent, dynamic territory war where you choose your own bite-sized sorties.
- **Solo Apache Survival Tips for Pretense:**
  - Check the **F10 map** for recon/intel before flying into an un-scouted town (invisible ZU-23s and MANPADS punish blind approaches).
  - **FOB-hop** forward to rearm/refuel near the front line instead of flying 30-minute transits every sortie.
  - Keep sessions short: knock out one enemy outpost or supply convoy, RTB to a forward pad, and save/quit while ahead.

---

## Phase 4: Multi-Crew Co-op (The Ultimate Fun Multiplier)

George AI is great for learning solo, but nothing in DCS beats flying the Apache with **a second human in the other seat**:
- Dividing the cockpit in half (one person flies, one person runs TEDAC/FCR/weapons) immediately cuts workload by 50% and doubles immersion.
- Try pairing up with a friend on a private sandbox server or joining a casual, helicopter-friendly PvE multiplayer server/squadron once you can hover, transition, and employ Hellfires reliably.

---

## Curated Resources

| Resource | Best Used For | Link |
| :--- | :--- | :--- |
| **Chuck's Guide — DCS AH-64D** | Lookup manual for every switch, MFD page, and weapon flow (don't read cover-to-cover) | [chucksguides.com/aircraft/dcs/ah-64d](https://chucksguides.com/aircraft/dcs/ah-64d/) · [Local PDF](reference/DCS%20AH-64D%20Guide.pdf) |
| **CasmoTV (YouTube)** | Real-world Apache pilot insights on flying, symbology, and tactics | [youtube.com/@CasmoTV](https://www.youtube.com/@CasmoTV) |
| **Eagle Dynamics (YouTube)** | Official Wags tutorials on FCR, Hellfires, George AI, and new features | [youtube.com/@EagleDynamics](https://www.youtube.com/@EagleDynamics) |
| **Grim Reapers (YouTube)** | Quick "how do I press the button for X" video lookups | [youtube.com/@GrimReapers](https://www.youtube.com/@GrimReapers) |
| **DCS Built-In Manual** | Official reference PDF installed locally with the module | `<DCS install>\Mods\aircraft\AH-64D\Doc\` |
| **Your Pilot & CP/G Diagrams** | Visual VKB Gladiator stick cheat sheets (also on your DCS kneeboard) | [Pilot Guide](README.md) · [PLT PNG](diagrams/ah-64d_plt_diagram.png) · [CPG PNG](diagrams/ah-64d_cpg_diagram.png) |

---

## Progress Log

Use this table to track sessions and park questions for off-clock lookup instead of breaking flow mid-flight:

| Date | Session | What Clicked | Parking-Lot Questions | Fun (1–5) |
| :--- | :--- | :--- | :--- | :---: |
| 2026-12-20 | Phase 0 (Sandbox) | Copied Kobuleti Range; tuned Collective user curve, Rudder curve/Sat Y, and Central Position pedal trim | Resolved: kept real-Apache TADS MAN TRK; baked 8× AGM-114K + 2× M151 rockets + FCR into AH64D_Sandbox_Range.miz | |
| 2026-12-20 | A1 (Eyes On) | Controls feel much better; front seat with George flying let me focus on TADS, IAT, 30 mm gun, and Hellfire LOBL | Steady hover still difficult; had rockets loaded after rearming but could not shoot them | |
| | A2 (SAL Hellfire) | | | |
| | B1 (Hover Lab) | | | |
| | A3 (George Pilot) | | | |
| | B2 (Cruise & Land) | | | |
| | A4 (FCR + RF Hellfire) | | | |
| | B3 (George CPG) | | | |
| | B4 (Pilot Rockets) | | | |
| | B5 (NOE Hot Sandbox) | | | |
