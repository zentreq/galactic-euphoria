# 4. OCCEAN EBB

Build 920 · USB product `Galaxia EBB Lab` · update identity `SDK-Galaxia_920`

> Bench candidate. Offline DSP, native link and FWSC checks passed. Physical playback, controls, USB and worst-case callback performance have not been qualified. Read [2. Installation and recovery](Installation-and-Recovery.md) before attempting a test.

## 4.1 Catch a moment

EBB holds a slice of the sound that has just happened. A rolling stereo micro-loop buffer continuously remembers incoming audio. A separate stereo wet engine can produce echo, space or wash. A shared-buffer granular reader offers an alternate texture via the bench console. The dry signal remains present. Nominal audio rate: 44,118 Hz; the loop records at half rate (22,059 Hz) with stereo PCM16 storage.

## 4.2 Find the controls

![Galaxia factory front panel with numbered positions.](assets/v3/galaxia-front.png)

[SVG source](assets/v3/galaxia-front.svg)

If you have the purple Elemental Pro, use the same numbers in [1. Hardware at a glance](Hardware.md#12-elemental-pro--front-panel). Calibration and physical behavior still require a test.

| No. | Firmware control | What it changes |
|---:|---|---|
| 1 | **LENGTH** | About 2.9 ms to 2.23 s of recent audio; applied at next capture, limited to available audio |
| 2 | **RATE / MODE** | Nine positions: loop playback rate and wet processing |
| 3 | **WET RETURN** | 0–100%; audible when wet is enabled |
| 4 | **LOOP RETURN** | 0–100%; audible when a loop is held |
| 5 | **ECHO TIME** | 25–350 ms; also affects the echo component of wash |
| 6 | **CROSS** | Blends wet output into subsequent recording, loop into wet feed, and crossfeeds echo channels |
| 11 | **LED** | Green component = wet enabled; red = loop held |
| 12 | **WET** | Press to toggle wet return |
| 13 | **CAPTURE** | Press to hold or release the loop |

The wet return starts off, and retrospective recording begins on boot. A wet toggle only reduces the audible wet return; internal wet processing and cross coupling can continue. To capture clean input, turn CROSS down. LENGTH changes do not resize a loop already held.

## 4.3 Capture the sound that just happened

![Retrospective recording timeline: the recent interval before the capture press becomes the held loop.](assets/v3/ebb-retrospective.png)

[SVG source](assets/v3/ebb-retrospective.svg)

![Three visual steps: set Length 1, press Capture 13, turn Rate/Mode 2.](assets/v3/ebb-capture.png)

[SVG source](assets/v3/ebb-capture.svg)

1. After recovery is qualified and dry audio is verified, set CROSS (6) to minimum, LOOP RETURN (4) moderate, WET RETURN (3) low, RATE / MODE (2) to position 1 and LENGTH (1) around the middle.
2. Play briefly, **then** press CAPTURE (13). The last selected interval of input loops; the LED red component should show the held state.
3. Turn LOOP RETURN down before large parameter changes. Try positions 4 and 7 for reverse or half-speed playback.
4. Press CAPTURE again to release. The loop fades, discards the old capture and starts recording a new rolling buffer. There is no permanent sample storage or undo.

**Try it:** play two contrasting notes and capture immediately after the second. Change LENGTH only after releasing and catch a different part of the phrase. The held length does not update while the loop is held.

## 4.4 Rate and wet modes

Rotate RATE / MODE (2) to choose one of nine combinations. Forward plays at original speed; reverse plays backwards; half speed extends duration and lowers pitch.

| Position | Loop rate | Wet mode |
|---:|---|---|
| 1 | Forward | Echo |
| 2 | Forward | Space |
| 3 | Forward | Wash |
| 4 | Reverse | Echo |
| 5 | Reverse | Space |
| 6 | Reverse | Wash |
| 7 | Half speed | Echo |
| 8 | Half speed | Space |
| 9 | Half speed | Wash |

- **Echo:** damped stereo feedback delay.
- **Space:** four-line ETHER FDN reverb fed from dry/loop mix.
- **Wash:** echo feeds the space engine for smeared repeats.

The core also has reverse-half-speed and double-speed readers, but this adapter does not expose them on the selector.

## 4.5 Let the loop enter the space

1. With a quiet held loop playing back, press WET (12).
2. Select a wet mode with RATE / MODE (2) and raise WET RETURN (3) slowly.
3. Move ECHO TIME (5) to change repeats in Echo and Wash.
4. Raise CROSS (6) gradually to hear the interaction between the wet return and loop. Return CROSS to minimum before recording clean input.

The output mixes dry, loop and wet returns with a gain normalization intended to retain headroom. It is not a measured limiter or guarantee against glitches. Use quiet monitoring.

## 4.6 Grain texture and bench console

| Command | Action |
|---|---|
| G | Toggle grain reader (held loop required); up to six overlapping readers, fixed console-selected size, density, position, scatter and spread |
| C | Clear held capture and rolling history; the loop fades and recording starts again |
| M | Report held/wet/grain state, engine bytes, callback counters and peak timing |
| P | Reset callback counters |
| h | Show help |

**Try it:** hold a loop, lower LOOP RETURN, send G via the bench console, then slowly raise the loop return. Send G again to leave grain mode.

`callback_budget_ticks` corresponds to the nominal 128-frame, ~2.90 ms block. `callback_deadline_hits` should stay zero; this measures the app callback, not the entire SDK interrupt. The 54,560-byte static headroom is a linker result, not a measurement of runtime stack/CPU headroom.

## 4.7 Current limits

The portable core contains experimental overdub, wet hold, colour clock, crush, drive and additional rates. These are **not exposed by build 920's physical panel or console**; the grain texture uses fixed settings, and decay is fixed in the native adapter. Clock sync, saved presets, MIDI parameter automation, reactive slicing and user-selectable recording routes are not implemented. There is no independent wet bypass or global power-off preservation of loops.

[← 3. Galaxia Pro Lab](Galaxia-Pro-Lab.md) · [5. Downloads and verification →](../firmware/bench-901-920/README.md) · [Original source](https://github.com/zentreq/pocket-updater/tree/0622a2ae351c6ea1d9662ae6183f054e0073f348/build-only/occean-suite/ebb)
