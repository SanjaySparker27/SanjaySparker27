<a href="https://sanjaysparker27.github.io/SanjaySparker27/"><img src="images/banner.png" alt="Autonomy stack: command, autonomy, perception, flight control, airframes and tools" width="100%"></a>

### Autonomy, from the operator's hand to the airframe.

A flight-tested tailsitter VTOL, an AI-native ground control station, swarms, GPS-free navigation, flight firmware and the tools behind them, built as one stack. Every project below feeds another. Private work is described by its features only.

**[Open the interactive portfolio →](https://sanjaysparker27.github.io/SanjaySparker27/)**

---

## KESTRAL-10K · quad tailsitter electric VTOL

**Tailsitter swarms that watch, decide and intercept.** Launches straight up, cruises on its wings, decides on board. No pilot, no runway, no GPS needed.

<table><tr><td width="50%"><img src="images/kestral-render.jpg" alt="KESTRAL-10K render" width="100%"></td><td width="50%"><img src="images/kestral-close.jpg" alt="KESTRAL-10K in real flight" width="100%"></td></tr></table>

| Flight log · 02 Dec 2026, Bangalore | | Design specification | |
| :-- | :-- | :-- | :-- |
| Top ground speed, logged | **168 km/h** | Flight time | 50–70 min |
| First flight | **6.7 km** | Range | 70–100 km |
| Airborne | 5 min 31 s | Cruise speed | 80–94 km/h |
| On the wing | 3 min 37 s | Payload | up to 5 kg |
| Transitions | 2 | Take-off mass | 8.4 kg |
| Launch | vertical, no runway | Navigation | GNSS + EGO-SIGHT camera positioning |

<sub>Design figures; endurance and range testing in progress.</sub>

## <img src="images/aigis-logo.png" width="34" align="top"> AIGIS · one operator, every vehicle, plain words

AI-native ground control for air, land, sea-surface and subsurface vehicles on ArduPilot and PX4. Give a goal in plain words; AIGIS plans it, flies it, re-plans it and reports back. Every order, from a person or the AI, is checked before it is sent.

<table><tr><td width="50%"><img src="images/aigis-fly-3d.jpg" alt="AIGIS 3D terrain view" width="100%"><br><sub>Photoreal 3D terrain · live fleet</sub></td><td width="50%"><img src="images/aigis-swarm.jpg" alt="AIGIS swarm control" width="100%"><br><sub>Swarm control</sub></td></tr><tr><td><img src="images/aigis-video-cv.jpg" alt="AIGIS on-board detection" width="100%"><br><sub>On-board detection, no cloud</sub></td><td><img src="images/aigis-mission-survey.jpg" alt="AIGIS mission planning" width="100%"><br><sub>Mission planning</sub></td></tr></table>

| AI that flies with you | From one drone to a swarm | Built for contested skies |
| :-- | :-- | :-- |
| AI copilot · objective autonomy · voice command (0.66 s to act) | Swarm control: formation, leader election, task allocation | Guardian limits on every order · 104/104 unsafe AI commands refused |
| On-board detect and track, no cloud | Survey grids, orbits, corridors, structure scans | GPS spoof detection 0.45 s · jamming detection 0.44 s |
| Onboard brain: finishes the task if the link is cut (2.0–3.3 s handover) | Smart routes around terrain, buildings, zones and aircraft | Air-traffic avoid 1.05 s · wind-aware reserve |
| Satellite change · photo geolocation · courses of action | Precision landing, even on a moving deck | Tamper-evident log · arming always confirmed by a human |

## Experience & journey

Founder in robotics and autonomy. **4+ years** in unmanned systems · **100+ UAVs** built and configured · avionics across **4 defense UAS programs** · **50+** commercial missions led at >99% reliability.

| When | Role / milestone | Highlights |
| :-- | :-- | :-- |
| Apr 2022 – Apr 2023 | UAV Engineer · AIC-PECF | 12 kg / 70 min hybrid VTOL delivery; LiDAR + EO/IR fusion; 20 km autonomous missions |
| Jun – Sep 2023 | UAV Operations Head · Garuda Aerospace | 50+ commercial missions, >99% operational reliability |
| Oct – Dec 2023 | Robotics Engineer, GNC · Autosky Aerospace | VIO on Jetson <100 ms; YOLO debris detection; 20+ missions >95% success |
| Jan – Sep 2024 | System Engineer · Autosky Aerospace | Custom antennas and RF front ends: ~40% more range, field-verified |
| Oct 2024 – Dec 2025 | Lead UAV Developer, Avionics · Zebu Intelligent Systems | Avionics for 4 defense UAS programs; ship-relative landing; GPS-denied navigation |
| Jan 2026 – now | **Founder** · robotics & autonomy | Humanoid robotics, custom hardware, AI-native autonomy; PX4 firmware R&D |
| Jun 2026 | **AIGIS begins** | AI-native ground control; multi-domain by Oct, 3,683 commits |
| 02 Dec 2026 | **KESTRAL-10K flight-tested** | 168 km/h logged, 6.7 km, two transitions |

## How the work connects

```mermaid
flowchart LR
  subgraph command["01 · Command"]
    aigis["AIGIS GCS"]
    sparkk["SPARKK"]
  end
  subgraph autonomy["02 · Autonomy & AI"]
    skills["Spark Agent Skills"]
  end
  subgraph perception["03 · Perception & navigation"]
    sighthold["SIGHTHOLD"]
    egosight["EGO-SIGHT"]
    egotrack["EGO-TRACK"]
    mantis["MANTIS Painter"]
  end
  subgraph flight["04 · Flight control & firmware"]
    hurl["HURL"]
    micoair["MicoAir firmware"]
    ardupilot["ArduPilot Spark"]
    px4["PX4 Spark"]
    rato["RATO controller"]
  end
  subgraph airframe["05 · Airframes & sim-to-real"]
    kestral["KESTRAL-10K"]
    y6["Y6 coax copter"]
    wavel["WAVEL-V2"]
    gcssim["Ground Station Simulator"]
    gzmac["Gazebo on macOS"]
  end
  subgraph tools["06 · Builder tools"]
    bible["Drone Builder's Bible"]
    convert["CyberConvert"]
  end
  aigis --- sparkk
  aigis --- skills
  aigis --- sighthold
  aigis --- egosight
  aigis --- egotrack
  aigis --- gcssim
  aigis --- ardupilot
  aigis --- px4
  aigis --- kestral
  micoair --- sparkk
  skills --- sparkk
  skills --- y6
  egotrack --- sighthold
  mantis --- sighthold
  kestral --- sighthold
  egosight --- egotrack
  egosight --- gzmac
  egosight --- px4
  egosight --- kestral
  egotrack --- gzmac
  gzmac --- mantis
  hurl --- micoair
  ardupilot --- hurl
  ardupilot --- micoair
  ardupilot --- px4
  ardupilot --- kestral
  rato --- y6
  bible --- rato
  kestral --- y6
  kestral --- wavel
  gzmac --- y6
  bible --- y6
  wavel --- y6
  convert --- wavel
```

#### 01 · Command
<sub>Where an operator sees and directs everything.</sub>

| Project | What it does | Built with | |
| :-- | :-- | :-- | :-- |
| **[AIGIS GCS](https://sanjaysparker27.github.io/SanjaySparker27/#aigis)** | An AI-native ground control station for air, ground, surface and underwater vehicles on ArduPilot and PX4. | Desktop app · 3D maps · MAVLink · ArduPilot & PX4 | `private` |
| **[SPARKK](https://sanjaysparker27.github.io/SanjaySparker27/#sparkk)** | A ground station in the pilot's hand: telemetry screens and setup tools for the RadioMaster TX16S. | EdgeTX · ELRS / CRSF · MAVLink | `private` |

#### 02 · Autonomy & AI
<sub>Software that plans, coordinates and checks itself.</sub>

| Project | What it does | Built with | |
| :-- | :-- | :-- | :-- |
| **[Spark Agent Skills](https://sanjaysparker27.github.io/SanjaySparker27/#skills)** | 173 instruction packs that turn coding agents into domain specialists. | Agent skills · Python · Shell | `private` |

#### 03 · Perception & navigation
<sub>Seeing, tracking and navigating without GPS.</sub>

| Project | What it does | Built with | |
| :-- | :-- | :-- | :-- |
| **[SIGHTHOLD](https://sanjaysparker27.github.io/SanjaySparker27/#sighthold)** | Track the target the operator chose, keep the lock, and say clearly when it is lost. | Python · C++ · Computer vision | `private` |
| **[EGO-SIGHT](https://sanjaysparker27.github.io/SanjaySparker27/#egosight)** | GPS-free navigation: a downward camera gives the autopilot its position when GPS is gone or lying. | Python · Gazebo · PX4 · ArduPilot | `private` |
| **[EGO-TRACK](https://sanjaysparker27.github.io/SanjaySparker27/#egotrack)** | A gimbal drone finds a ground vehicle, locks on, locates it and follows it. | Python · Gazebo · ArduCopter SITL | `private` |
| **[MANTIS Painter](https://github.com/SanjaySparker27/mantis_painter)** | Real-time tracking that keeps hold of one object, with precise pan/tilt camera control. | Python · OpenCV · Gazebo | `public` |

#### 04 · Flight control & firmware
<sub>What runs on the flight controller.</sub>

| Project | What it does | Built with | |
| :-- | :-- | :-- | :-- |
| **[HURL](https://sanjaysparker27.github.io/SanjaySparker27/#hurl)** | Throw-to-launch for ArduPilot multicopters: throw it, and it starts itself and holds a hover. | ArduPilot · C++ | `private` |
| **[MicoAir firmware](https://github.com/SanjaySparker27/micoair-firmware)** | Ready-built ArduPilot firmware and recovery bootloader for the MicoAir H743 v2. | ArduPilot · STM32H7 | `public` |
| **[ArduPilot Spark](https://github.com/SanjaySparker27/ardupilot_spark)** | Working fork of ArduPilot behind the firmware and SITL work on this page. | C++ · ArduPilot | `public` |
| **[PX4 Spark](https://github.com/SanjaySparker27/PX4-SPARK)** | Working fork of PX4 used for simulation and board bring-up. | C++ · PX4 | `public` |
| **[RATO controller](https://sanjaysparker27.github.io/SanjaySparker27/#rato)** | Motor-controller design exploring field-oriented control, encoder feedback and CAN. | FOC · CAN · Embedded | `design` |

#### 05 · Airframes & sim-to-real
<sub>Vehicles designed, simulated and tuned before they fly.</sub>

| Project | What it does | Built with | |
| :-- | :-- | :-- | :-- |
| **[KESTRAL-10K](https://sanjaysparker27.github.io/SanjaySparker27/#kestral)** | Quad tailsitter electric VTOL: launches straight up, cruises on its wings, decides on board. No runway. | Quad tailsitter · ArduPlane · AIGIS GCS | `flight-tested` |
| **[Y6 coax copter](https://sanjaysparker27.github.io/SanjaySparker27/#y6)** | A coaxial Y6 heavy-lift copter taken from simulation to first flight. | ArduCopter · Gazebo · SITL | `private` |
| **[WAVEL-V2](https://sanjaysparker27.github.io/SanjaySparker27/wavel-v2.html)** | An interactive aircraft design study with a 3D model and design notes. | Three.js · Web | `live page` |
| **[Ground Station Simulator](https://sanjaysparker27.github.io/SanjaySparker27/drone-sim.html)** | A browser-based ground-station simulation interface. Open it and fly. | JavaScript · Web | `live page` |
| **[Gazebo on macOS](https://github.com/SanjaySparker27/gz-sim-macos-fix)** | Fixes and scripts to run Gazebo with PX4 SITL on Apple Silicon. | Shell · Gazebo Harmonic · PX4 | `public` |

#### 06 · Builder tools
<sub>Utilities that make the rest faster to build.</sub>

| Project | What it does | Built with | |
| :-- | :-- | :-- | :-- |
| **[Drone Builder's Bible](https://github.com/SanjaySparker27/drone-builders-bible)** | A drone-building reference with calculators and a companion Python library. | HTML / JS · Python | `public` |
| **[CyberConvert](https://github.com/SanjaySparker27/CyberConvert)** | A private, offline 3D model converter with a built-in viewer. | Python · Flask · Three.js | `public` |

<sub>[All public repositories](https://github.com/SanjaySparker27?tab=repositories) · Private projects are listed by capability only; source, pipelines and data are not public.</sub>
