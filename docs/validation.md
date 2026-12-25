# Validation and limitations

## Model and versions

The live upstream README identifies Freo S as a BX3 device using ThingModel JSON rather than the Freo X Ultra protobuf protocol. In the initial real installation, live integration v0.10.15 and Narwal – Cloud v0.28.1 were used. Versions and capabilities may change; check the upstream release notes.

## Evidence scope

| Check | Result |
|---|---|
| Live configuration entry loaded | Observed on one Freo S |
| Live battery, status, docked, charging, problem and error sensors | Observed |
| Cleaning mode, water level, passes and suction choices | Entities/attributes observed; writes not tested |
| Cleaning progress, area, time, current room and schedules | Entities discovered; behavior during an active cleaning session not tested by this project |
| Room IDs | Multiple numeric segments discovered; room naming and area mapping not tested |
| Cloud consumables and last cleaning record | Observed on the optional cloud integration |
| Dashboard | Original storage configuration saved and read back; public templates are anonymized derivatives |
| Visual rendering of the public templates in HA | Not yet verified |
| Physical start, pause, resume, stop, return and room cleaning | Not yet verified by this project |
| Live map image | Not supported for Freo S per live upstream documentation |

No personal sensor values, device identifiers, credentials, or home data are necessary to reproduce the setup. The template is not a promise of feature support for every Freo S account, region, or firmware.

## Supervised test checklist

- Confirm the new dashboard points to the intended robot and no more than one live control integration.
- While present and with the cleaning route clear, start a short clean, check status and progress, pause, resume, stop and return to dock one action at a time.
- Check settings with the robot docked first. Consult upstream guidance regarding live versus next-clean preferences. Record whether the selected value is applied on the next supervised clean.
- Match room IDs to physical rooms before attempting native area cleaning, and verify a single room first.
- Check the consumable values against the Narwal app. Do not reset counters merely to test them.
- Report only redacted results and relevant version information. Do not publish a full diagnostic dump.

## Source separation

All dashboard cards use built-in Home Assistant features. The two community integrations remain separately installed and maintained. The project includes no Narwal protocol implementation, login code, firmware, upstream assets or third-party source.
