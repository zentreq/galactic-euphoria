# 1. Hardware at a glance

The same physical control numbers are used throughout this guide. The white inscriptions on the blue Galaxia and purple Elemental Pro are the **factory labels**; they do not change when a custom application is installed. The numbered descriptions in [3. Galaxia Pro Lab](Galaxia-Pro-Lab.md) and [4. OCCEAN EBB](OCCEAN-EBB.md) describe what the experimental firmware actually does.

## Models in perspective

The diagrams below use new, versioned high-resolution PNG previews generated from the transparent, editable SVG masters. This avoids inconsistent SVG loading and code-preview behavior in mobile browsers. Use the SVG links for the original vectors.

<img src="assets/v3/galaxia-overview.png" alt="Galaxia three-quarter view — blue enclosure, ribbed knobs, two footswitches, side audio jacks and top connectors." width="300"> <img src="assets/v3/elemental-pro-overview.png" alt="Elemental Pro three-quarter view — purple enclosure, stock lettering and shared hardware geometry." width="300">

[Galaxia SVG](assets/v3/galaxia-overview.svg) · [Elemental Pro SVG](assets/v3/elemental-pro-overview.svg) · [Original cover linework SVG](assets/v3/galaxia-cover-linework.svg)

The perspective views use the original Galaxia manual cover's vector drawing, with flat-color surfaces and the factory inscriptions. The front views below are the numbered reference plates.

## 1.1 Galaxia — front panel

![Galaxia front panel: six knobs, four side audio jacks, centre LED and two footswitches, numbered 1–13.](assets/v3/galaxia-front.png)

[SVG source](assets/v3/galaxia-front.svg)

## 1.2 Elemental Pro — front panel

![Elemental Pro front panel with original purple finish and factory lettering; same physical numbers.](assets/v3/elemental-pro-front.png)

[SVG source](assets/v3/elemental-pro-front.svg)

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

The left and right sides are defined with the face upward and the knobs away from you. The two side drawings are direct exterior views with the face upward. **LEFT side (outputs): knobs LEFT, footswitches RIGHT; OUT MONO (7) then OUT STEREO (8) from left to right. RIGHT side (inputs): footswitches LEFT, knobs RIGHT; IN STEREO (10) then IN MONO (9) from left to right.** The top connector edge is opposite the footswitches. The new Galaxia photographs establish the proportions and placement of the jack collars, hex nuts, enclosure screws, knob profiles and feet.

### Left side — outputs

![Galaxia left connector side: knobs left, footswitches right, OUT MONO 7 then OUT STEREO 8.](assets/v3/galaxia-left.png)

[SVG source](assets/v3/galaxia-left.svg)

### Right side — inputs

![Galaxia right connector side: footswitches left, knobs right, IN STEREO 10 then IN MONO 9.](assets/v3/galaxia-right.png)

[SVG source](assets/v3/galaxia-right.svg)

### Top edge — USB and power

![Galaxia top edge viewed directly from outside: DC input 15 at left, USB-C 14 at right and slightly lower.](assets/v3/galaxia-top.png)

[SVG source](assets/v3/galaxia-top.svg)

Looking straight at the top end, with the knobs above the enclosure, **DC IN (15)** is the square-mounted barrel socket on the left and **USB-C (14)** is the smaller horizontal port on the right, slightly lower. This is the direct end-on view; it is reversed from the order as seen looking down at the front face.

## 1.4 Elemental Pro — connectors

### Left side — outputs

![Elemental Pro left side: knobs left, footswitches right, OUT MONO 7 then OUT STEREO 8.](assets/v3/elemental-pro-left.png)

[SVG source](assets/v3/elemental-pro-left.svg)

### Right side — inputs

![Elemental Pro right side: footswitches left, knobs right, IN STEREO 10 then IN MONO 9.](assets/v3/elemental-pro-right.png)

[SVG source](assets/v3/elemental-pro-right.svg)

### Top edge — USB and power

![Elemental Pro top edge, DC input 15 at left and USB-C 14 at right; layout provisional.](assets/v3/elemental-pro-top.png)

[SVG source](assets/v3/elemental-pro-top.svg)

The Galaxia factory manual identifies the audio jacks as separate 6.35 mm (1/4 inch) TS jacks. It identifies the DC supply as 9 V centre-negative, and USB-C power as 5 V (1 A adapter recommended). **For Elemental Pro, verify the markings and model-specific power specification on your own unit.** The top-edge positions are now photo-confirmed for Galaxia. For Elemental Pro, the side details, top-edge order and shared depth remain inferred from the Galaxia enclosure and prior front photographs, not confirmed by an Elemental Pro connector-side photograph. All drawings preserve visual proportions rather than measured dimensions. The illustrations are not service drawings or proof of PCB/revision compatibility.

## 1.5 Connecting a first signal

Only proceed after reading [2. Installation and recovery](Installation-and-Recovery.md) and demonstrating the required recovery gates on this particular unit.

1. With monitoring turned down and equipment powered off, connect a mono source to **IN MONO (9)**.
2. Connect **OUT MONO (7)** to a suitable amplifier, interface or mixer input. Verify the unit's supply before powering on.
3. For a stereo connection, use the additional **IN STEREO (10)** and **OUT STEREO (8)** jacks as appropriate; verify both channels independently. These stock port labels identify physical sockets, not proof of channel routing under experimental firmware.
4. Start with low monitoring and wet returns. Verify dry audio first.

Do not apply PACIFIC's power supply or TRS routing instructions to this hardware. Neither custom build is hardware-qualified. In particular, do not infer that a shared SDK target means all hardware revisions are safe to flash.

[← Manual index](README.md) · [2. Installation and recovery →](Installation-and-Recovery.md)

---

Illustrations: original Galaxia manual page 1 (perspective vector linework) and page 3 (front-panel vector contours), supplied product photographs (factory colors, inscriptions and Galaxia connector-side placement), supplied Nano Banana generated views (additional perspective and elevation reference), and original colored schematic side elevations. The photographs take precedence wherever the generated references differ. Reference numbering was revised for this guide. Logos identify physical models only; this project is unofficial. The original artwork is transparent SVG; the inline figures are PNG previews, not photographs or exact mechanical drawings.
