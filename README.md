# Narwal Freo S for Home Assistant

A community dashboard and setup guide for the **Narwal Freo S (BX3)**, assembled by BELA-smart-home. It combines working live telemetry with optional cloud consumable information, without modifying or redistributing either upstream integration.

[Lietuviška instrukcija](README.lt.md)

> **Early community release.** Live telemetry and the dashboard configuration were verified on one Freo S installation. Physical movement commands, room-specific cleaning and live preference writes have not yet been tested by this project. The upstream integrations are independently maintained and experimental. This repository is a dashboard template, not an integration or an installable HACS component.

## What is included

| Capability | Live integration | Optional cloud integration |
|---|---|---|
| Robot state, battery, docked, charging, error | Observed | — |
| Cleaning area, progress, duration, current room | Entities present; active-clean readings not yet verified by this project | — |
| Start, resume, pause, stop, return to dock | Controls configured; physical commands not yet tested by this project | — |
| Suction, clean mode, water level, passes | Entities present; writes not yet verified by this project | — |
| Room IDs and schedules | Read-only display; room mapping not yet tested | — |
| Consumable life, remaining/used hours, maintenance due | — | Available where reported |
| Last cloud cleaning record | — | Available where reported |
| Live map image | Not provided for Freo S | Not verified |

The dashboard uses built-in Home Assistant cards and requires **Home Assistant 2026.5 or later** because it uses shortcut cards. The upstream integration supports native room-to-area mapping on 2026.3+; individual room cleaning is not exposed as direct buttons in these templates.

## 1. Install the integrations

1. Install [Narwal Robot Vacuum](https://github.com/pafeeu/narwal-integration) via HACS → Custom repositories → Integration. Follow its README and restart Home Assistant as instructed.
2. In Settings → Devices & services → Add integration, select Narwal Robot Vacuum. Sign in with your Narwal app account and choose its actual registered region. Do not copy someone else's account details.
3. Check that the vacuum and its battery/status sensors actually report data.
4. Optionally install [Narwal – Cloud](https://github.com/jverret1989/Narwal-Cloud) via HACS as a separate integration for consumables and cloud history. Follow its README. Keep experimental robot commands off in this second integration; the dashboard routes commands only to the live vacuum.
5. The two integrations used here have distinct domains (`narwal` and `narwal_maintenance`). **Do not install another integration that also uses the `narwal` domain**, including the alternative local integration described in the live upstream README. If the optional cloud integration does not expose the expected maintenance entities on your model/region, use the live-only template instead.

## 2. Choose a dashboard and map your entities

- [Full dashboard](dashboard/full.template.json): both integrations, four views.
- [Live-only dashboard](dashboard/live-only.template.json): live integration alone, three views.

Actual Home Assistant entity IDs differ from installation to installation. The placeholder names in these files are not product IDs or real entities. No Narwal credentials, device IDs, home addresses, remote URLs, room names or telemetry values from the original household are included.

**Recommended: local renderer (Python 3, no dependencies or network access).**

Download or clone this repository. Open a terminal in its root directory:

```bash
cp entities.example.json entities.local.json
python3 tools/render_dashboard.py --variant full --list-entities
```

On Windows, copy the file using File Explorer or `Copy-Item entities.example.json entities.local.json` in PowerShell, and use `py -3` instead of `python3` if needed.

Open Settings → Devices & services → Entities in Home Assistant. For each required placeholder, fill the corresponding value in `entities.local.json` with the actual entity ID of the intended robot. For example, the placeholder `vacuum.narwal_example_live_robot` must point to the vacuum from **Narwal Robot Vacuum**. Entity IDs vary, so do not copy the example key as its value. Match maintenance entities to **Narwal – Cloud** only. The live-only variant ignores the cloud placeholders.

```bash
python3 tools/render_dashboard.py --variant full
# Or choose the live-only variant:
# python3 tools/render_dashboard.py --variant live-only
```

This produces `dashboard.generated.json`. The renderer rejects missing IDs, wrong entity domains, duplicate values and unchanged placeholders. It never connects to Home Assistant, reads passwords or sends robot commands. The generated dashboard and local mapping should remain private. The first run refuses to overwrite an existing output; use `--force` only if you intend to replace it.

If a required sensor is missing in your installation, do not invent an entity ID: choose the better-matching variant or adapt the template to remove the missing card(s) before rendering. Advanced users can also replace the placeholders manually.

## 3. Import into Home Assistant

1. Make a **new**, empty storage-mode dashboard (Settings → Dashboards → Add dashboard). Do not replace your existing Home dashboard. If possible, back up your existing dashboard configuration.
2. Open the new dashboard, enter edit mode, and open the three-dot menu → **Raw configuration editor**.
3. Paste the entire contents of `dashboard.generated.json` (JSON is valid YAML syntax), save and reload the dashboard.
4. Check each card against the correct robot. The interface displays movement actions only in the relevant robot states and asks for confirmation, but the actions still move the real device. Test while present and supervise the robot.

## Rooms, schedules and troubleshooting

- See the live vacuum's `rooms` attribute and the Rooms & history view. Where supported, map vacuum segments to your Home Assistant areas using the vacuum entity settings. Follow the [upstream room-cleaning guide](https://github.com/pafeeu/narwal-integration#clean-area). Check IDs before selecting a specific room. There is no live map image for Freo S in the live integration.
- The schedules sensor is displayed read-only. This dashboard does not write or delete schedules.
- Water level, mode and passes may be next-clean preferences; consult the upstream Freo S documentation for current behavior. A live preference change can affect an ongoing clean.
- If live status is unavailable, check account region, cloud connectivity, the exact product support and integration logs; a working consumable sensor is not evidence that MQTT robot commands work.
- Never post credentials, tokens, MQTT device names, network details, full diagnostic dumps or real household maps in a public issue. Share only redacted evidence.

## Credits and status

- [pafeeu/narwal-integration](https://github.com/pafeeu/narwal-integration) — live robot telemetry and commands, including Freo S ThingModel JSON support.
- [jverret1989/Narwal-Cloud](https://github.com/jverret1989/Narwal-Cloud) — consumable monitoring and cloud cleaning records.
- BELA-smart-home — portable Home Assistant dashboard configuration, setup guide, and local entity-mapping tool.

This project is independent and unofficial, not affiliated with Narwal or Home Assistant. Each upstream project retains its own licensing and authorship. No upstream source has been copied into this repository.

### Roadmap

- [ ] Supervised verification of start, pause, resume, stop and return to dock.
- [ ] Verify preferences and active-clean telemetry on Freo S.
- [ ] Verify room-to-area mapping and cleaning of individual rooms.
- [ ] Collect additional redacted model/region feedback and choose a reuse license for this repository.
- [ ] Share findings with upstream authors and the Home Assistant community; evaluate an appropriate HACS distribution only if warranted.

See [validation notes](docs/validation.md) for what has and has not been tested.
