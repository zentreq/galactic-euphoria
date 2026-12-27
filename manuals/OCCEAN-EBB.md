# OCCEAN EBB — user manual

Build 920 · USB product `Galaxia EBB Lab` · update identity `SDK-Galaxia_920`

> Bench candidate: offline DSP, native link and FWSC checks passed. Physical playback, controls, USB and worst-case callback performance have not been qualified. Read [Installation and Recovery](https://github.com/zentreq/galactic-euphoria/blob/main/manuals/Installation-and-Recovery.md) before attempting a test.

## What it does

EBB combines a rolling stereo micro-loop buffer with an independent stereo wet engine. The loop captures the sound immediately preceding a switch press rather than asking you to start a new take. A shared-buffer granular reader offers an alternate texture via the bench console. The wet engine can produce echo, space or wash. The dry signal remains present. The nominal audio rate is 44,118 Hz; the loop records at half rate, 22,059 Hz, with stereo PCM16 storage.

## Panel guide

Use physical positions instead of the printed stock effect names. Calibration and physical behavior still require a test.

| Position | Function | Range / notes |
| --- | --- | --- |
| Top left | Capture length | About 2.9 ms to 2.23 s of recent audio; applied at next capture, limited to available audio |
| Top centre | Playback rate + wet mode | Nine positions, see table |
| Top right | Wet return level | 0–100%; audible when wet is enabled |
| Bottom left | Loop return level | 0–100%; audible when a loop is held |
| Bottom middle | Echo time | 25–350 ms; also affects the echo component of wash |
| Bottom right | Cross coupling | Blends wet output into subsequent recording; blends loop into wet feed and crossfeeds echo channels |
| Left footswitch | Wet return on/off | Green LED component when enabled |
| Right footswitch | Capture/release loop | Red LED component when held |

The wet return starts off, and the retrospective recording begins on boot. A wet toggle only reduces the audible wet return; internal wet processing and cross coupling can continue. To capture clean input, turn cross down. Capture length changes do not resize a loop already held.

## Selector

| Position | Loop rate | Wet mode |
| --- | --- | --- |
| 1 | Forward | Echo |
| 2 | Forward | Space |
| 3 | Forward | Wash |
| 4 | Reverse | Echo |
| 5 | Reverse | Space |
| 6 | Reverse | Wash |
| 7 | Half speed | Echo |
| 8 | Half speed | Space |
| 9 | Half speed | Wash |

Forward plays at original speed; reverse plays backwards; half speed extends playback duration and lowers pitch. Mode changes alter the wet return:

- **Echo:** damped stereo feedback delay.
- **Space:** four-line ETHER FDN reverb fed from dry/loop mix.
- **Wash:** echo feeds the space engine for smeared repeats.

The core also has reverse-half-speed and double-speed readers, but this adapter does not expose them on the selector.

## Capture and perform

1. After recovery is qualified and dry audio is verified, set cross to minimum, loop return moderate, wet return low, selector 1 and capture length around the middle.
2. Play briefly, then press the right footswitch. The last selected interval of input loops; the LED red component indicates held state.
3. Try positions 4 and 7 for reverse or half-speed playback. Turn the loop return down before large parameter changes.
4. Enable the wet return with the left switch and explore the three modes. Raise cross gradually for wet/loop interaction; start at minimum to avoid unintended wet recording.
5. Press the right switch again to release the held loop. It fades, discards the old capture and starts recording a new rolling buffer. There is no permanent sample storage or undo.

The output mixes dry, loop and wet returns with a gain normalization intended to retain headroom. It is not a measured limiter or guarantee against glitches. Use quiet monitoring.

## Grain texture and bench console

| Command | Action |
| --- | --- |
| G | Toggle grain reader (held loop required); up to six overlapping readers, fixed console-selected size, density, position, scatter and spread |
| C | Clear held capture and rolling history; the loop fades and recording starts again |
| M | Report held/wet/grain state, engine bytes, callback counters and peak timing |
| P | Reset callback counters |
| h | Show help |

`callback_budget_ticks` corresponds to the nominal 128-frame, ~2.90 ms block. `callback_deadline_hits` should stay zero; this measures the app callback, not the entire SDK interrupt. The 54,560-byte static headroom is a linker result, not a measurement of runtime stack/CPU headroom.

## Current limits

The portable core contains experimental overdub, wet hold, colour clock, crush, drive and additional rates. These are **not exposed by build 920's physical panel or console**; the grain texture uses fixed settings, and decay is fixed in the native adapter. Clock sync, saved presets, MIDI parameter automation, reactive slicing and user-selectable recording routes are not implemented. There is no independent wet bypass or global power-off preservation of loops.

[Download, checksums and build record](https://github.com/zentreq/galactic-euphoria/blob/main/firmware/bench-901-920/README.md) · [Original source](https://github.com/zentreq/pocket-updater/tree/0622a2ae351c6ea1d9662ae6183f054e0073f348/build-only/occean-suite/ebb)
