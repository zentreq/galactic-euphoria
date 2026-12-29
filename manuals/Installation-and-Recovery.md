# 2. Installation and recovery

These FWSC packages are offline-validated bench candidates for the shared AC791N Galaxia SDK platform. They are **not official stock firmware, a stable release, or a hardware-qualified build**. The packages carry an `UNTESTED` name. Do not install on another M-VAVE family, assume a shared board guarantees a hardware revision match, or use these on performance-critical equipment.

## 2.1 Before any device write

- Identify the physical model and revision. Only the Galaxia/Elemental Pro SDK platform is intended. Test one pedal at a time; the other remains stock.
- Preserve two verified reads of the **same unit's** original full 1 MiB flash, compare them, keep an offline copy and record its SHA-256. Never use another unit's backup or share device-specific backups publicly.
- Prove independent cold-ROM recovery without relying on the running app and verify a read-only recovery/restore route. If this gate is missing, stop; a nonbooting app may leave the pedal inaccessible.
- Read the pinned upstream [GalaxiaSDK installation and recovery documentation](https://github.com/dhilowitz/GalaxiaSDK/blob/60820d5780ee0cca42fa96f3a22906d60decc53b/docs/INSTALL.md). First establish the unmodified SDK passthrough baseline, stereo audio and stock restoration on that unit.
- Download the intended FWSC and verify its exact full digest from [901 / 920 Downloads](../firmware/bench-901-920/README.md) [921 Downloads](../firmware/bench-921/README.md), or [922 Downloads](../firmware/bench-922/README.md). On macOS, `shasum -a 256 filename.fwsc`; Linux, `sha256sum filename.fwsc`; Windows PowerShell, `Get-FileHash filename.fwsc -Algorithm SHA256`. Compare all 64 hexadecimal characters.
- Never rename a raw BIN as FWSC, substitute a different package in a loader session, defeat identity checks, deliberately corrupt flash or assume successful compilation implies a safe installation.

## 2.2 Guarded experimental installation

Only after all recovery prerequisites have been demonstrated: use a supported, reviewed updater workflow and its verified backup and package identity checks. Pocket Updater's historical stereo-pedal candidate admission supports numeric SDK-Galaxia identities and full local SHA approval, but this particular hardware update path is not yet qualified. The pinned SDK documentation describes the upstream USB MIDI alternative. Use the actual detected identity, exact same verified file, stable power and one connected unit; do not bypass confirmation or use force options. The loader's intermediate identity may differ from the final app identity.

If an update appears stalled, reports an unexpected identity or fails to restart: stop, preserve power if the loader is active, collect the observed updater log and USB/MIDI identity and follow the reviewed recovery procedure. Do not blindly retry, swap packages or power-cycle during a write. If the device is unresponsive, use the already proven recovery route; seek help with a redacted diagnostic report before additional writes.

## 2.3 Qualification checklist (after successful guarded install)

- Exact post-restart identity: `SDK-Galaxia_901` (Pro Lab), `SDK-Galaxia_920` (EBB 920), `SDK-Galaxia_921` (EBB 921), or `SDK-Galaxia_922` (EBB 922).
- Quiet monitoring; check dry input/output, L-only and R-only routes, mono duplication, all knob/selector positions and both switches.
- Test each effect/route separately before both effects, high feedback or cross, grain mode or USB audio. Capture long enough to reveal glitches and record callback timing, late blocks and deadline hits.
- Check normal audio/USB re-enumeration, recovery and exact same-unit stock restoration with the reviewed procedure.
- Report test duration, model/revision, FWSC SHA, updater version, settings, observed identity, console counters and audio observations. Redact serials and other unit identifiers. Do not post raw flash, credentials or device-private captures.

The repository's offline validation does not establish pedal boot, hardware timing, USB reliability, physical GUI handoff or cold recovery. No tested stable release is claimed.

[← 1. Hardware at a glance](Hardware.md) · [3. Galaxia Pro Lab →](Galaxia-Pro-Lab.md)
