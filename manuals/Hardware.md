# 1. Hardware at a glance

The same physical control numbers are used throughout this guide. The white inscriptions on the blue Galaxia and purple Elemental Pro are the **factory labels**; they do not change when a custom application is installed. The numbered descriptions in [3. Galaxia Pro Lab](Galaxia-Pro-Lab.md) and [4. OCCEAN EBB](OCCEAN-EBB.md) describe what the experimental firmware actually does.

## 1.1 Galaxia — front panel

![Galaxia front panel: six knobs, four side audio jacks, centre LED and two footswitches, numbered 1–13.](assets/galaxia-front.svg)

## 1.2 Elemental Pro — front panel

![Elemental Pro front panel with original purple finish and factory lettering; same physical numbers.](assets/elemental-pro-front.svg)

| No. | Physical control | Galaxia factory inscription | Elemental Pro factory inscription |
|---:|---|---|---|
| 1 | Upper left knob | DECAY | TIME |
| 2 | Upper centre, nine-position selector | ROOM … LOFI | ANALOG … PATTERN |
| 3 | Upper right knob | MIX | FEEDBACK |
| 4 | Lower left knob | TONE | MIX |
| 5 | Lower centre knob | LEND | PARAM |
| 6 | Lower right knob | MOD | MOD |
| 7 | Left upper audio jack | OUT MONO | OUT MONO |
| 8 | Left lower audio jack | OUT STEREO | OUT STEREO |
| 9 | Right upper audio jack | IN MONO | IN MONO |
| 10 | Right lower audio jack | IN STEREO | IN STEREO |
| 11 | Central status LED | — | — |
| 12 | Left footswitch | ON/OFF | ON/OFF MODE |
| 13 | Right footswitch | HOLD | TAP HOLD |
| 14 | Top-edge USB-C | USB-C | USB-C (verify unit) |
| 15 | Top-edge barrel power | DC IN | DC IN (verify unit) |

## 1.3 Galaxia — connectors

The left and right sides are defined with the face upward and the knobs away from you. Each side drawing is oriented with the selector end on the left. The top connector edge is opposite the footswitches.

### Left side — outputs

![Galaxia left connector side; OUT MONO 7 and OUT STEREO 8.](assets/galaxia-left.svg)

### Right side — inputs

![Galaxia right connector side; IN MONO 9 and IN STEREO 10.](assets/galaxia-right.svg)

### Top edge — USB and power

![Galaxia top edge: USB-C 14 and DC input 15.](assets/galaxia-top.svg)

## 1.4 Elemental Pro — connectors

### Left side — outputs

![Elemental Pro left side, OUT MONO 7 and OUT STEREO 8.](assets/elemental-pro-left.svg)

### Right side — inputs

![Elemental Pro right side, IN MONO 9 and IN STEREO 10.](assets/elemental-pro-right.svg)

### Top edge — USB and power

![Elemental Pro top edge, USB-C 14 and DC input 15; layout provisional.](assets/elemental-pro-top.svg)

The Galaxia factory manual identifies the audio jacks as separate 6.35 mm (1/4 inch) TS jacks. It identifies the DC supply as 9 V centre-negative, and USB-C power as 5 V (1 A adapter recommended). **For Elemental Pro, verify the markings and model-specific power specification on your own unit.** The top-edge positions and shared case depth for Elemental Pro are schematic assumptions, not measured dimensions. The illustrations are not service drawings or proof of PCB/revision compatibility.

## 1.5 Connecting a first signal

Only proceed after reading [2. Installation and recovery](Installation-and-Recovery.md) and demonstrating the required recovery gates on this particular unit.

1. With monitoring turned down and equipment powered off, connect a mono source to **IN MONO (9)**.
2. Connect **OUT MONO (7)** to a suitable amplifier, interface or mixer input. Verify the unit's supply before powering on.
3. For a stereo connection, use the additional **IN STEREO (10)** and **OUT STEREO (8)** jacks as appropriate; verify both channels independently. These stock port labels identify physical sockets, not proof of channel routing under experimental firmware.
4. Start with low monitoring and wet returns. Verify dry audio first.

Do not apply PACIFIC's power supply or TRS routing instructions to this hardware. Neither custom build is hardware-qualified. In particular, do not infer that a shared SDK target means all hardware revisions are safe to flash.

[← Manual index](README.md) · [2. Installation and recovery →](Installation-and-Recovery.md)

---

Illustrations: original Galaxia manual page 3 (front-panel vector contours), supplied product photographs (factory colors and inscriptions), original schematic side elevations. Reference numbering was revised for this guide. Logos identify physical models only; this project is unofficial. Illustrations are transparent SVGs, not photographs or exact mechanical drawings.
