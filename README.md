# Galactic Euphoria

Independent custom firmware for the M-VAVE Galaxia / Elemental Pro SDK platform.

**Experimental bench distribution — not a stable or hardware-qualified release.** Do not install before verifying same-unit stock backup and independent cold-ROM recovery.

| Firmware | Build | User manual | FWSC |
| --- | --- | --- | --- |
| Galaxia Pro Lab | 901 | [Manual](manuals/Galaxia-Pro-Lab.md) | [Galaxia-Pro-Lab-901-UNTESTED.fwsc](firmware/bench-901-920/Galaxia-Pro-Lab-901-UNTESTED.fwsc) |
| OCCEAN EBB (reported working) | 920 | [Manual](manuals/OCCEAN-EBB.md) | [OCCEAN-EBB-Lab-920-UNTESTED.fwsc](firmware/bench-901-920/OCCEAN-EBB-Lab-920-UNTESTED.fwsc) |
| OCCEAN EBB (texture candidate) | 921 | [Manual](manuals/OCCEAN-EBB-921.md) · [Wiki](https://github.com/zentreq/galactic-euphoria/wiki/OCCEAN-EBB-921) | [OCCEAN-EBB-Lab-921-UNTESTED.fwsc](firmware/bench-921/OCCEAN-EBB-Lab-921-UNTESTED.fwsc) |
| OCCEAN EBB (rhythm candidate) | 922 | [Manual](manuals/OCCEAN-EBB-922.md) · [Wiki](https://github.com/zentreq/galactic-euphoria/wiki/OCCEAN-EBB-922) | [OCCEAN-EBB-Lab-922-UNTESTED.fwsc](firmware/bench-922/OCCEAN-EBB-Lab-922-UNTESTED.fwsc) |

- [Illustrated user guide](manuals/README.md) — numbered hardware and firmware chapters.
- [Wiki](https://github.com/zentreq/galactic-euphoria/wiki) — manuals, installation readiness, controls and experimental use.
- Downloads, SHA-256 and validation evidence: [901 / 920](firmware/bench-901-920/README.md) · [921](firmware/bench-921/README.md) · [922](firmware/bench-922/README.md)
- [Installation and recovery requirements](manuals/Installation-and-Recovery.md)
- [Source, credits and licenses](SOURCE.md)

The FWSCs are byte-exact outputs of public Pocket Updater CI: [901 / 920 run 52177647599](https://github.com/zentreq/pocket-updater/actions/runs/52177647599), [921 run 52432845964](https://github.com/zentreq/pocket-updater/actions/runs/52432845964), [922 run 52436404339](https://github.com/zentreq/pocket-updater/actions/runs/52436404339). The owner reports 920 boots and produces audible effects; individual modes and full hardware qualification are open. 921 and 922 passed native and container validation but have not been tested on hardware. No builds in this distribution repository. The files are independent original DSP applications plus public SDK dependencies, not stock firmware. No affiliation with or endorsement by M-VAVE, JieLi or SDK contributors.
