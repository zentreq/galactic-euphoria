# 4B. OCCEAN EBB — texture and freeze

Build **921** · USB product `Galaxia EBB Lab 921` · update identity `SDK-Galaxia_921`

**Experimental firmware; offline validated, not hardware tested.** The owner reported audible delay/reverb and successful operation of [920](OCCEAN-EBB.md) on Galaxia, but some modes appeared ineffective. Keep 920 as the reported-working baseline. 921 is a separate candidate, not an overwrite of that build.

[Download 921 FWSC](https://github.com/zentreq/galactic-euphoria/raw/f84d07308e05a5dc29ee8c0939ad834d82230a73/firmware/bench-921/OCCEAN-EBB-Lab-921-UNTESTED.fwsc) · [Checksums and build evidence](../firmware/bench-921/README.md) · [Installation and recovery](Installation-and-Recovery.md)

> **A newer separate experimental candidate is available:** [922 Rhythm guide](OCCEAN-EBB-922.md). This guide describes 921 only; its two-page gestures remain correct for that build.

## 4B.1 Two engines, two control pages

EBB continuously records recent stereo input. Capture the past with the right switch; turn the left switch on to hear the wet engine. Dry sound remains present. The two engines can interact through CROSS.

921 adds a second, physical-knob control page for grain blend, grain size, saturation, feedback/decay, and virtual clock/crush. An optional wet freeze captures the sustained wet history. Haze replaces 920's Wash with a new octave-up, crossfaded pitched wash and ETHER reverb. These are independent experimental effects inspired by the creative possibilities of Bad Mood, not a reconstruction of its proprietary algorithms or a claim of matching sound.

## 4B.2 Find the controls

The six physical knob positions correspond to the [Galaxia panel](Hardware.md#11-galaxia--front-panel). Factory names below are physical landmarks; custom functions depend on the page. Elemental Pro shares numbering in the hardware guide but 921 is not qualified for that unit.

### Play page — starts here at power-on

![Play page: numbered knobs and switch gestures](assets/v4/ebb-921-play.png)

[Editable transparent SVG](assets/v4/ebb-921-play.svg)

### Texture page — hold the right switch for 0.6 seconds

![Texture page: five remapped knobs, selector unchanged](assets/v4/ebb-921-texture.png)

[Editable transparent SVG](assets/v4/ebb-921-texture.svg)

| No. | Factory Galaxia | Play | Texture |
|---:|---|---|---|
| 1 | DECAY | LENGTH (2.9 ms to 2.23 s on next capture) | GRAIN SIZE (20–300 ms, nonlinear) |
| 2 | Effect names | RATE / MODE | RATE / MODE (always live) |
| 3 | MIX | WET RETURN | GRAIN BLEND |
| 4 | TONE | LOOP RETURN | DRIVE (wet and loop saturation) |
| 5 | LEND | ECHO TIME (25–350 ms) | DECAY / FEEDBACK (echo and space) |
| 6 | MOD | CROSS (link the engines) | CLOCK + CRUSH (wet/loop coloration) |

**Clock positions:** 0 = full counterclockwise, 50 = noon, 100 = full clockwise (approximate sweep percentages, not degrees or measured ADC values). Knob arrows in the diagrams illustrate example settings, not exact detent calibration.

### Switches and light

| Action | Result |
|---|---|
| Tap and release left (12, ON/OFF) | Toggle wet return; starts off |
| Hold left at least 0.6 s | Latch/unlatch wet freeze; latching enables wet |
| Tap and release right (13, HOLD) | Capture/release loop |
| Hold right at least 0.6 s | Switch Play ↔ Texture without capturing/releasing |
| Green steady / pulsing | Wet on / wet frozen |
| Red steady on Play | Loop held |
| Red brief pulses or dips on Texture | Texture page active; red base state still indicates capture |

A short tap takes effect **on release** in 921, so the firmware can distinguish taps from holds. Do not hold the right switch to capture. Switch and LED behavior above describes code intent; please report differences on hardware. Toggling wet off also clears freeze.

### Pick up a knob before turning it

On changing pages, the five shared knobs keep their previous values in memory. Move each physical knob to or through the saved value before it changes the effect. This prevents a sudden parameter jump. The pickup window is about ±2.3% of the ADC range. The selector does not require pickup.

At startup Texture values are approximately **grain size 34**, **grain blend 0**, **drive 0**, **decay/feedback 50**, **clock/crush 0**. Sweep toward the remembered value if a knob seems unresponsive; on returning to Play, cross the previous Play setting. These settings persist across page changes, not power cycles.

## 4B.3 Select the sound

The nine expected factory detents, counterclockwise to clockwise:

| Loop playback ↓ / Wet engine → | Echo | Space | Haze |
|---|---|---|---|
| Forward | 1 ROOM | 2 HALL | 3 PLATE |
| Reverse | 4 SPRING | 5 SHIMMER | 6 CLOUD |
| Half-speed (~octave down) | 7 BLOOM | 8 SWELL | 9 LOFI |

**Echo:** adjustable delay; feedback is on Texture knob 5. **Space:** four-line ETHER tail; Texture knob 5 adjusts decay. **Haze:** two-head crossfade pitch treatment nominally an octave up, feeding ETHER with a direct pitched blend; Play knob 5 adjusts delay time. Not a polyphonic pitch shifter; pitch accuracy and character require listening tests.

The rows only change held loop playback. If there is no held loop, positions 1/4/7, 2/5/8 and 3/6/9 are wet-engine equivalents. To hear all three rows, capture a phrase with clear attacks and pitch changes. To distinguish the columns, enable WET and raise WET RETURN. In Space with CROSS at 0, Play ECHO TIME has no intended audible effect.

## 4B.4 Start with two independent channels

Use quiet monitoring before every recipe. Set the desired page and reacquire knobs before changing settings. Release any held loop, cancel freeze, and set WET off for a fresh start.

1. Play page: CROSS 0, LOOP RETURN 0, selector 1, WET RETURN 40, ECHO TIME 70.
2. Tap left to enable WET. Play one note and stop; listen for echo. Select 2, then 3, repeating the same note.
3. Tap left to turn wet off. LENGTH 50, LOOP RETURN 60, selector 1.
4. Play a short phrase for at least 2 seconds. Tap and release right while the last sound is present; stop playing. The most recent ~1.1 seconds should repeat.
5. Turn selector to 4, then 7. Listen for reverse and half-speed. Tap right again to release.

## 4B.5 Sound recipes

### A. Particle cloud — grain fragments without a computer

![Five visual steps to capture, open Texture, raise grain blend, adjust grain size and return to Play](assets/v4/ebb-921-grain.png)

[Editable transparent SVG](assets/v4/ebb-921-grain.svg)

1. Play page: WET off, CROSS 0, LENGTH 70, LOOP RETURN 60, selector 7 (half-speed) or 1 (forward). Capture a changing phrase with a short right tap.
2. Hold right 0.6 s to open Texture. The loop continues.
3. Knob 3 (MIX): at first use, move to 0 to pick up GRAIN BLEND, then slowly to 85. Compare with 0 for ordinary loop playback.
4. Knob 1 (DECAY): cross the stored value (34 at power-on), then turn toward 20 for shorter grains. Increase toward 75 for broad fragments.
5. Optional: knob 4 (TONE), pick up at 0, raise DRIVE to 20. Knob 6 (MOD), pick up at 0, raise CLOCK + CRUSH to 35.
6. Hold right again to return to Play. Grain settings remain active. Tap right to release the loop when done.

Grain blend controls the mixture of straight loop and up to six overlapping bounded grain readers; it does not raise the overall loop level. A captured loop and nonzero LOOP RETURN are required. Grain density, scatter and spread are fixed in this candidate.

### B. Frozen atmosphere — sustain a wet tail

![Three steps: sound, hold left to latch freeze, hold again to release](assets/v4/ebb-921-freeze.png)

[Editable transparent SVG](assets/v4/ebb-921-freeze.svg)

1. Play: CROSS 0, LOOP RETURN 0, WET RETURN 60, selector 2 (Space) or 1 (Echo).
2. If a tail is too short, hold right to enter Texture; pick up knob 5 at 50 (or the remembered value), then raise DECAY / FEEDBACK to 75. Hold right again to return.
3. Tap left to enable WET. Play a chord, then **hold left for 0.6 s while the tail still sounds**. Listen through the green-pulsing hold. Play another note: dry remains audible, but new input is gated from the frozen wet history.
4. Hold left again to release and resume live wet processing. Alternatively tap left to turn wet off and clear freeze.

Freeze works in Echo, Space and Haze. It holds the wet history, not the retrospective loop. Feedback is close to unity, not mathematically infinite; the bounded PCM history can evolve or decay. Keep levels low.

### C. Rising haze — upper harmonic wash

1. Play: release any loop, CROSS 0, LOOP RETURN 0, WET RETURN 60, ECHO TIME 60–80, selector 3 (PLATE landmark).
2. Enable WET with a short left tap. Play a sparse melody or single plucks. Compare position 2 (Space) with 3 (Haze).
3. Hold right, pick up knob 5, vary DECAY / FEEDBACK from 30 to 75. Hold right to return to Play.
4. For a held wash, use recipe B. For darker texture, try Texture DRIVE and CLOCK + CRUSH gently.

Expected: an octave-coloured, diffuse pitched trail rather than 920's plain echo-fed wash. Actual pitch fidelity and listening impression are open hardware tests.

### D. Degraded radio — colour either return

1. Play: enable Echo with selector 1, ECHO TIME 65, WET RETURN 45; or use a captured loop with LOOP RETURN 60.
2. Hold right to Texture. Pick up knob 6 at its remembered value, try 40; compare with 0. Pick up knob 4, try 25.
3. Return to Play, reacquire return level and adjust to taste. Set colour controls to 0 on Texture to restore clean returns.

Clock + Crush links virtual sample holding (up to /16) and quantization (down to roughly five bits); it colours both returns, not the dry signal. It does not alter physical codec rate or transport speed. Drive colours both returns. Neither control requires a loop if wet is enabled.

### E. Recapture a space — cross the engines

1. Play: selector 3, ECHO TIME 70, WET RETURN 55, wet on; LENGTH 90, LOOP RETURN 55, CROSS 0.
2. Raise CROSS gradually to 60. Play a chord and tap right while the tail sounds; stop playing.
3. Select 6 for reversed loop + Haze, or 9 for half-speed + Haze. Optionally enter Texture for a grain blend or drive.
4. Lower CROSS and compare; release the loop. CROSS uses one shared amount for wet-to-record, loop-to-wet and echo crossfeed. Internal processing can continue with wet off.

## 4B.6 If a control seems to do nothing

| Observation | Check |
|---|---|
| No echo or room | WET enabled, Play WET RETURN raised. Start with selector 1 and ECHO TIME 70. |
| Three selector positions sound alike | A row requires a held loop, and the wet column repeats in each row. Use distinct attacks. |
| No grains | Held loop, Play LOOP RETURN raised; enter Texture and cross the saved GRAIN BLEND value before turning up. |
| Knob doesn't respond after page change | Move through the old page value. Check the red page indicator. |
| Echo time not audible in Space | Expected at CROSS 0; adjust DECAY / FEEDBACK in Texture instead. |
| Freeze seems empty | Start with an audible sustained wet tail; wet enabled, WET RETURN raised, hold left long enough. |
| Colour inaudible | Raise a return; dry remains clean. Pick up Texture knob 4 or 6 before changing it. |
| Glitches / clipping / no audio | Lower monitoring and returns, turn off freeze and cross, release the loop. Stop testing if persistent and report diagnostics. |

## 4B.7 Bench feedback

Please note the physical pedal, hardware revision, exact FWSC SHA, updater version and post-restart identity. Run recipes A–E separately, record which selector positions and controls are audible, test mono and stereo routing, and check release/recovery. Record the observed LED gestures rather than assuming calibration.

Optional console (if accessible): `M` prints selector (0–8), texture page, pickup mask (bits 0–4 for five shared pots), grain settings, freeze and callback timing; `P` resets timing counters; `G` switches grain blend between zero/max; `F` toggles freeze; `T` toggles page; `C` clears capture/history. The 128-frame deadline is about 2.9 ms; no deadline hits expected, but hardware must confirm.

**Build results:** native PI32v2 35,352-byte application; 387,888 bytes static RAM used, 54,480 free. Identical repeat BIN and ELF, FWSC checksums/target/structure validated. Synthetic tests confirmed distinct wet outputs, all nine mode mappings, pickup, gestures and freeze input rejection. This does not measure real-time hardware headroom, physical knob calibration, sonic parity, or recovery. Further work: reactive slicing, independent pitch intervals, rhythmic patterns and independent routing/clock coupling.

[920 guide](OCCEAN-EBB.md) · [Hardware](Hardware.md) · [Installation and recovery](Installation-and-Recovery.md) · [921 evidence](../firmware/bench-921/README.md) · [Pocket Updater CI](https://github.com/zentreq/pocket-updater/actions/runs/52432845964) · [Estate Lake full archive](https://github.com/zentreq/estate-lake/tree/07535c3cbfb506ef68a3a34804aa095fe2a91003/firmware/occean-suite/ebb/artifacts/pocket-updater-fwsc-52432845964)
