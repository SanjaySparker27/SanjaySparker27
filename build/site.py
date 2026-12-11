"""Builds index.html and README.md from one project list, so the site and the
GitHub profile never disagree.  Run: python3 build/site.py

Content rule: features only. No pipelines, algorithms, parameters or code from
private repositories; private projects link to their card on the site, not to source.
"""
import html
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GH = "https://github.com/SanjaySparker27"
SITE = "https://sanjaysparker27.github.io/SanjaySparker27/"

LAYERS = [
    ("command", "01", "Command", "Where an operator sees and directs everything."),
    ("autonomy", "02", "Autonomy & AI", "Software that plans, coordinates and checks itself."),
    ("perception", "03", "Perception & navigation", "Seeing, tracking and navigating without GPS."),
    ("flight", "04", "Flight control & firmware", "What runs on the flight controller."),
    ("airframe", "05", "Airframes & sim-to-real", "Vehicles designed, simulated and tuned before they fly."),
    ("tools", "06", "Builder tools", "Utilities that make the rest faster to build."),
]

# id, name, layer, visibility, link, pitch, features, stack, status, connects
P = [
    dict(id="aigis", name="AIGIS GCS", layer="command", vis="private",
         pitch="An AI-native ground control station for air, ground, surface and underwater vehicles on ArduPilot and PX4.",
         feats=["Photoreal 3D map with real terrain, buildings and live vehicle models, in 2D, 3D or on the globe",
                "Fleet control and swarm formations that re-form when a vehicle drops out",
                "Draw an area on the map and get a mission: survey, orbit, corridor or search, lifted over terrain and rooftops",
                "Live video with on-device detection, target lock, geolocation and follow",
                "AI copilot (Ask, Command, Autonomous) behind a deterministic safety gate the operator always confirms",
                "Built-in simulated fleets, full vehicle setup and a tamper-evident event log"],
         stack="Desktop app · 3D maps · MAVLink · ArduPilot & PX4",
         status="In active development",
         links=["sparkk", "skills", "sighthold", "egosight", "egotrack", "gcssim", "ardupilot", "px4"]),
    dict(id="sparkk", name="SPARKK", layer="command", vis="private",
         pitch="A ground station in the pilot's hand: telemetry screens and setup tools for the RadioMaster TX16S.",
         feats=["Five full-screen pages: 3D attitude, moving map, battery and link, flight-controller messages",
                "Flight-controller setup from the radio, refused while armed and double-confirmed",
                "'Find Model' locator that beeps faster as the signal strengthens",
                "Desktop preview of every screen and an offline map-tile downloader"],
         stack="EdgeTX · ELRS / CRSF · MAVLink",
         status="In use on the bench",
         links=["aigis", "micoair"]),
    dict(id="skills", name="Spark Agent Skills", layer="autonomy", vis="private",
         pitch="173 instruction packs that turn coding agents into domain specialists.",
         feats=["Ground-control, ArduPilot and PX4 tuning, tailsitter and EdgeTX know-how",
                "Studios for documents, slide decks, logos and video",
                "One install script for Claude Code, Codex and other SKILL.md agents"],
         stack="Agent skills · Python · Shell",
         status="Used daily to build everything on this page",
         links=["aigis", "y6", "sparkk"]),
    dict(id="sighthold", name="SIGHTHOLD", layer="perception", vis="private",
         pitch="Track the target the operator chose, keep the lock, and say clearly when it is lost.",
         feats=["Operator-selected target; holds and re-locks through occlusion",
                "Explicit lost-target reporting instead of silent drift",
                "Benchmark suite and comparison films, including an FPV chase"],
         stack="Python · C++ · Computer vision",
         status="Work in progress",
         links=["aigis", "egotrack", "mantis"]),
    dict(id="egosight", name="EGO-SIGHT", layer="perception", vis="private",
         pitch="GPS-free navigation: a downward camera gives the autopilot its position when GPS is gone or lying.",
         feats=["A downward camera matches the ground to an onboard map and tells the autopilot where it is",
                "1.2 m median position error flying on camera only; 0.33% drift per 500 m without a map",
                "Catches a 50 m GPS spoof in 0.4 s; 17 to 24 Hz position updates",
                "Works with ArduPilot and PX4; offline replay of real flights"],
         stack="Python · Gazebo · PX4 · ArduPilot",
         status="Closed-loop SITL tests, 668 to 898 s without GPS",
         links=["aigis", "egotrack", "gzmac"]),
    dict(id="egotrack", name="EGO-TRACK", layer="perception", vis="private",
         pitch="A gimbal drone finds a ground vehicle, locks on, locates it and follows it.",
         feats=["Drag a box on the live video to lock; one button to step to the next target",
                "Follow from behind, overhead, in an orbit, or glide-and-hover",
                "Works with or without GPS",
                "Live web view with map and target close-up"],
         stack="Python · Gazebo · ArduCopter SITL",
         status="Simulation only",
         links=["sighthold", "egosight", "aigis", "gzmac"]),
    dict(id="mantis", name="MANTIS Painter", layer="perception", vis="public", link=f"{GH}/mantis_painter", img="images/mantis-tracking.jpg",
         pitch="Real-time tracking that keeps hold of one object, with precise pan/tilt camera control.",
         feats=["Switch between a standard detector, a text-prompted detector and colour detection",
                "Keeps the same identity through brief drops",
                "Auto sweep across targets and auto zoom",
                "Runs on Gazebo or a webcam; can drive a Pi, ESP32 or Arduino"],
         stack="Python · OpenCV · Gazebo",
         status="Simulation and webcam",
         links=["sighthold", "gzmac"]),
    dict(id="hurl", name="HURL", layer="flight", vis="private",
         pitch="Throw-to-launch for ArduPilot multicopters: throw it, and it starts itself and holds a hover.",
         feats=["Detects the throw and the free fall that follows",
                "Starts the motors and recovers to a stable hover on its own",
                "Simulator build plus a build for the MicoAir743 board"],
         stack="ArduPilot · C++",
         status="Simulator build",
         links=["micoair", "ardupilot"]),
    dict(id="micoair", name="MicoAir firmware", layer="flight", vis="public", link=f"{GH}/micoair-firmware",
         pitch="Ready-built ArduPilot firmware and recovery bootloader for the MicoAir H743 v2.",
         feats=["Firmware for Mission Planner and QGroundControl plus a recovery bootloader",
                "Three documented flashing methods",
                "Sister build: a hexacopter with a forward pusher motor, flight mode and pusher on one slider"],
         stack="ArduPilot · STM32H7",
         status="Released",
         links=["hurl", "ardupilot", "sparkk"]),
    dict(id="ardupilot", name="ArduPilot Spark", layer="flight", vis="public", link=f"{GH}/ardupilot_spark",
         pitch="Working fork of ArduPilot behind the firmware and SITL work on this page.",
         feats=["Base for the custom builds (throw-launch, hexa-pusher, board ports)",
                "Includes an experimental custom vehicle type from 2022 (AIRSHIP_2)"],
         stack="C++ · ArduPilot",
         status="Contributor fork",
         links=["hurl", "micoair", "aigis", "px4"]),
    dict(id="px4", name="PX4 Spark", layer="flight", vis="public", link=f"{GH}/PX4-SPARK",
         pitch="Working fork of PX4 used for simulation and board bring-up.",
         feats=["PX4 side of the dual-autopilot work in the ground station and GPS-free navigation"],
         stack="C++ · PX4",
         status="Contributor fork",
         links=["aigis", "egosight", "ardupilot"]),
    dict(id="rato", name="RATO controller", layer="flight", vis="design",
         pitch="Motor-controller design exploring field-oriented control, encoder feedback and CAN.",
         feats=["Field-oriented control for actuators", "Encoder feedback loop", "CAN integration"],
         stack="FOC · CAN · Embedded",
         status="Design project",
         links=["y6", "bible"]),
    dict(id="kestral", name="KESTRAL-10K", layer="airframe", vis="flight", img="images/kestral-render.jpg",
         pitch="Quad tailsitter electric VTOL: launches straight up, cruises on its wings, decides on board. No runway.",
         feats=["Flight-tested in Bangalore: 168 km/h top ground speed logged, 6.7 km on the first flight",
                "5 min 31 s airborne, 3 min 37 s on the wing, 2 clean transitions",
                "Design figures: 50 to 70 min flight, 70 to 100 km range, up to 5 kg payload",
                "EO/IR gimbal with edge detect and track; GPS-free positioning from EGO-SIGHT"],
         stack="Quad tailsitter · ArduPlane · AIGIS GCS",
         status="Flight-tested 02 Dec 2026",
         links=["aigis", "egosight", "sighthold", "y6", "ardupilot", "wavel"]),
    dict(id="y6", name="Y6 coax copter", layer="airframe", vis="private", img="images/y6-rear_34.png",
         pitch="A coaxial Y6 heavy-lift copter taken from simulation to first flight.",
         feats=["Tuning playbook and first-flight checklist for coax yaw and big props",
                "Wiring-matched Gazebo and SITL model for stress tests",
                "Log-driven diagnosis of shake, flips and slow yaw"],
         stack="ArduCopter · Gazebo · SITL",
         status="SITL and bench",
         links=["kestral", "gzmac", "skills", "bible", "rato"]),
    dict(id="wavel", name="WAVEL-V2", layer="airframe", vis="page", link=f"{SITE}wavel-v2.html",
         pitch="An interactive aircraft design study with a 3D model and design notes.",
         feats=["Explorable 3D aircraft model", "Design notes alongside the model"],
         stack="Three.js · Web",
         status="Interactive study",
         links=["y6", "convert"]),
    dict(id="gcssim", name="Ground Station Simulator", layer="airframe", vis="page", link=f"{SITE}drone-sim.html",
         pitch="A browser-based ground-station simulation interface. Open it and fly.",
         feats=["Runs entirely in the browser", "Simulated vehicle and ground-station view"],
         stack="JavaScript · Web",
         status="Live",
         links=["aigis"]),
    dict(id="gzmac", name="Gazebo on macOS", layer="airframe", vis="public", link=f"{GH}/gz-sim-macos-fix",
         pitch="Fixes and scripts to run Gazebo with PX4 SITL on Apple Silicon.",
         feats=["Resolves the Qt version clash", "Environment and launch scripts", "PX4 + Gazebo smoke test"],
         stack="Shell · Gazebo Harmonic · PX4",
         status="Tested on Apple Silicon M1 to M3",
         links=["egosight", "egotrack", "mantis", "y6"]),
    dict(id="bible", name="Drone Builder's Bible", layer="tools", vis="public", link=f"{GH}/drone-builders-bible",
         pitch="A drone-building reference with calculators and a companion Python library.",
         feats=["Ten reference sections from frames to ESCs",
                "Eight calculators: thrust-to-weight, hover throttle, flight time, range, ESC and wire sizing",
                "ArduPilot and PX4 parameter, tuning and troubleshooting guides"],
         stack="HTML / JS · Python",
         status="Live",
         links=["y6", "rato"]),
    dict(id="convert", name="CyberConvert", layer="tools", vis="public", link=f"{GH}/CyberConvert",
         pitch="A private, offline 3D model converter with a built-in viewer.",
         feats=["More than 20 mesh, scene and CAD formats", "Preview before and after converting",
                "Runs fully locally; self-hosted web edition with batch conversion"],
         stack="Python · Flask · Three.js",
         status="Released",
         links=["wavel"]),
]
BY = {p["id"]: p for p in P}
# symmetric edges
for p in P:
    for q in p["links"]:
        if p["id"] not in BY[q]["links"]:
            BY[q]["links"].append(p["id"])

VIS_LABEL = {"public": "Public repo", "private": "Private · features only", "page": "Live page", "design": "Design", "flight": "Flight-tested"}
e = html.escape


def card(p):
    lay = next(l for l in LAYERS if l[0] == p["layer"])
    head = (f'<a class="card-title" href="{p["link"]}">{e(p["name"])} <span aria-hidden="true">↗</span></a>'
            if p.get("link") else f'<span class="card-title">{e(p["name"])}</span>')
    feats = "".join(f"<li>{e(f)}</li>" for f in p["feats"])
    chips = "".join(f'<a class="chip" href="#{q}" data-to="{q}">{e(BY[q]["name"])}</a>' for q in p["links"])
    media = f'<img class="card-img" src="{p["img"]}" alt="{e(p["name"])}" loading="lazy">' if p.get("img") else ""
    return f'''
      <article class="card{' has-img' if p.get('img') else ''}" id="{p["id"]}" data-layer="{p["layer"]}">{media}
        <header><span class="vis vis-{p["vis"]}">{VIS_LABEL[p["vis"]]}</span><span class="status">{e(p["status"])}</span></header>
        <h3>{head}</h3>
        <p class="pitch">{e(p["pitch"])}</p>
        <ul class="feats">{feats}</ul>
        <p class="stack">{e(p["stack"])}</p>
        <nav class="links" aria-label="Connected projects"><span>Connects to</span>{chips}</nav>
      </article>'''


EGO = """\n    <div class=\"ego-media\" aria-label=\"EGO-SIGHT media\">
      <figure><img src=\"images/egosight-viewer.jpg\" alt=\"EGO-SIGHT flight viewer flying a mission with GPS off\" width=\"1400\" height=\"615\" loading=\"lazy\"><figcaption>Flying a mission with GPS off: 1.03 m from truth, 2.5 km in</figcaption></figure>
      <figure><img src=\"images/egosight-match.jpg\" alt=\"Camera view matched to the onboard map\" width=\"1400\" height=\"613\" loading=\"lazy\"><figcaption>Camera view matched to the onboard map, India test</figcaption></figure>
    </div>
"""


def build_html():
    sections = []
    for lid, num, title, blurb in LAYERS:
        cards = "".join(card(p) for p in P if p["layer"] == lid and p["id"] != "aigis")
        if not cards:
            continue
        sections.append(f'''
    <section class="layer" id="layer-{lid}" aria-labelledby="h-{lid}">
      <div class="layer-head"><span class="num">{num}</span><h2 id="h-{lid}">{e(title)}</h2><p>{e(blurb)}</p></div>
      <div class="cards">{cards}
      </div>{EGO if lid == "perception" else ""}
    </section>''')
    graph = {"layers": [[l[0], l[2]] for l in LAYERS],
             "nodes": [{"id": p["id"], "name": p["name"], "layer": p["layer"], "vis": p["vis"]} for p in P],
             "edges": sorted({tuple(sorted((p["id"], q))) for p in P for q in p["links"]})}
    a = BY["aigis"]
    a_feats = "".join(f"<li>{e(f)}</li>" for f in a["feats"])
    a_chips = "".join(f'<a class="chip" href="#{q}" data-to="{q}">{e(BY[q]["name"])}</a>' for q in a["links"])
    tpl = open(os.path.join(ROOT, "build", "index.tpl.html")).read()
    out = (tpl.replace("{{SECTIONS}}", "".join(sections))
              .replace("{{GRAPH}}", json.dumps(graph, separators=(",", ":")))
              .replace("{{AIGIS_FEATS}}", a_feats)
              .replace("{{AIGIS_CHIPS}}", a_chips)
              .replace("{{COUNT}}", str(len(P)))
              .replace("{{LAYERS}}", str(len(LAYERS))))
    open(os.path.join(ROOT, "index.html"), "w").write(out)


def build_readme():
    L = []
    L.append(f'<a href="{SITE}"><img src="images/banner.png" alt="Autonomy stack: command, autonomy, perception, flight control, airframes and tools" width="100%"></a>\n')
    L.append("### Autonomy, from the operator's hand to the airframe.\n")
    L.append("A flight-tested tailsitter VTOL, an AI-native ground control station, swarms, GPS-free navigation, flight firmware and the tools behind them, built as one stack. "
             "Every project below feeds another. Private work is described by its features only.\n")
    L.append(f'**[Open the interactive portfolio →]({SITE})**\n')
    L.append("---\n")
    L.append("## KESTRAL-10K · quad tailsitter electric VTOL\n")
    L.append("**Tailsitter swarms that watch, decide and intercept.** Launches straight up, cruises on its wings, decides on board. No pilot, no runway, no GPS needed.\n")
    L.append('<table><tr><td width="50%"><img src="images/kestral-render.jpg" alt="KESTRAL-10K render" width="100%"></td>'
             '<td width="50%"><img src="images/kestral-close.jpg" alt="KESTRAL-10K in real flight" width="100%"></td></tr></table>\n')
    L.append("| Flight log · 02 Dec 2026, Bangalore | | Design specification | |\n| :-- | :-- | :-- | :-- |")
    rows = [("Top ground speed, logged", "**168 km/h**", "Flight time", "50–70 min"),
            ("First flight", "**6.7 km**", "Range", "70–100 km"),
            ("Airborne", "5 min 31 s", "Cruise speed", "80–94 km/h"),
            ("On the wing", "3 min 37 s", "Payload", "up to 5 kg"),
            ("Transitions", "2", "Take-off mass", "8.4 kg"),
            ("Launch", "vertical, no runway", "Navigation", "GNSS + EGO-SIGHT camera positioning")]
    for r in rows:
        L.append("| " + " | ".join(r) + " |")
    L.append("\n<sub>Design figures; endurance and range testing in progress.</sub>\n")
    L.append('## <img src="images/aigis-logo.png" width="34" align="top"> AIGIS · one operator, every vehicle, plain words\n')
    L.append("AI-native ground control for air, land, sea-surface and subsurface vehicles on ArduPilot and PX4. "
             "Give a goal in plain words; AIGIS plans it, flies it, re-plans it and reports back. Every order, from a person or the AI, is checked before it is sent.\n")
    L.append('<table><tr><td width="50%"><img src="images/aigis-fly-3d.jpg" alt="AIGIS 3D terrain view" width="100%"><br><sub>Photoreal 3D terrain · live fleet</sub></td>'
             '<td width="50%"><img src="images/aigis-swarm.jpg" alt="AIGIS swarm control" width="100%"><br><sub>Swarm control</sub></td></tr>'
             '<tr><td><img src="images/aigis-video-cv.jpg" alt="AIGIS on-board detection" width="100%"><br><sub>On-board detection, no cloud</sub></td>'
             '<td><img src="images/aigis-mission-survey.jpg" alt="AIGIS mission planning" width="100%"><br><sub>Mission planning</sub></td></tr></table>\n')
    L.append("| AI that flies with you | From one drone to a swarm | Built for contested skies |\n| :-- | :-- | :-- |")
    L.append("| AI copilot · objective autonomy · voice command (0.66 s to act) | Swarm control: formation, leader election, task allocation | Guardian limits on every order · 104/104 unsafe AI commands refused |")
    L.append("| On-board detect and track, no cloud | Survey grids, orbits, corridors, structure scans | GPS spoof detection 0.45 s · jamming detection 0.44 s |")
    L.append("| Onboard brain: finishes the task if the link is cut (2.0–3.3 s handover) | Smart routes around terrain, buildings, zones and aircraft | Air-traffic avoid 1.05 s · wind-aware reserve |")
    L.append("| Satellite change · photo geolocation · courses of action | Precision landing, even on a moving deck | Tamper-evident log · arming always confirmed by a human |")
    L.append("")
    L.append("## Experience & journey\n")
    L.append("Founder in robotics and autonomy. **4+ years** in unmanned systems · **100+ UAVs** built and configured · avionics across **4 defense UAS programs** · **50+** commercial missions led at >99% reliability.\n")
    L.append("| When | Role / milestone | Highlights |\n| :-- | :-- | :-- |")
    L.append("| Apr 2022 – Apr 2023 | UAV Engineer · AIC-PECF | 12 kg / 70 min hybrid VTOL delivery; LiDAR + EO/IR fusion; 20 km autonomous missions |")
    L.append("| Jun – Sep 2023 | UAV Operations Head · Garuda Aerospace | 50+ commercial missions, >99% operational reliability |")
    L.append("| Oct – Dec 2023 | Robotics Engineer, GNC · Autosky Aerospace | VIO on Jetson <100 ms; YOLO debris detection; 20+ missions >95% success |")
    L.append("| Jan – Sep 2024 | System Engineer · Autosky Aerospace | Custom antennas and RF front ends: ~40% more range, field-verified |")
    L.append("| Oct 2024 – Dec 2025 | Lead UAV Developer, Avionics · Zebu Intelligent Systems | Avionics for 4 defense UAS programs; ship-relative landing; GPS-denied navigation |")
    L.append("| Jan 2026 – now | **Founder** · robotics & autonomy | Humanoid robotics, custom hardware, AI-native autonomy; PX4 firmware R&D |")
    L.append("| Jun 2026 | **AIGIS begins** | AI-native ground control; multi-domain by Oct, 3,683 commits |")
    L.append("| 02 Dec 2026 | **KESTRAL-10K flight-tested** | 168 km/h logged, 6.7 km, two transitions |")
    L.append("")
    L.append("## How the work connects\n")

    L.append("```mermaid\nflowchart LR")
    for lid, num, title, _ in LAYERS:
        L.append(f'  subgraph {lid}["{num} · {title}"]')
        for p in P:
            if p["layer"] == lid:
                L.append(f'    {p["id"]}["{p["name"]}"]')
        L.append("  end")
    seen = set()
    for p in P:
        for q in p["links"]:
            k = tuple(sorted((p["id"], q)))
            if k in seen:
                continue
            seen.add(k)
            L.append(f"  {k[0]} --- {k[1]}")
    L.append("```\n")
    for lid, num, title, blurb in LAYERS:
        L.append(f"#### {num} · {title}\n<sub>{blurb}</sub>\n")
        L.append("| Project | What it does | Built with | |\n| :-- | :-- | :-- | :-- |")
        for p in P:
            if p["layer"] != lid:
                continue
            name = f'**[{p["name"]}]({p["link"]})**' if p.get("link") else f'**[{p["name"]}]({SITE}#{p["id"]})**'
            tag = {"public": "public", "private": "private", "page": "live page", "design": "design", "flight": "flight-tested"}[p["vis"]]
            L.append(f'| {name} | {p["pitch"]} | {p["stack"]} | `{tag}` |')
        L.append("")
    L.append(f'<sub>[All public repositories]({GH}?tab=repositories) · Private projects are listed by capability only; source, pipelines and data are not public.</sub>\n')
    open(os.path.join(ROOT, "README.md"), "w").write("\n".join(L))


if __name__ == "__main__":
    build_html()
    build_readme()
    print("built", len(P), "projects,", sum(len(p["links"]) for p in P) // 2, "links")
