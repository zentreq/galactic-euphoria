# Galaxia Pro Lab — user manual

Build 901 · USB product `Galaxia Pro Lab` · update identity `SDK-Galaxia_901`

> Bench candidate: offline DSP, native link and FWSC checks passed. Boot, audio, control response, noise, USB and sustained real-time performance have not yet been verified on hardware. Read [Installation and Recovery](https://github.com/zentreq/galactic-euphoria/blob/main/manuals/Installation-and-Recovery.md) before attempting a test.

## What it does

A stereo delay and a stereo eight-line feedback-delay-network (FDN) reverb run independently. Use either effect, both together, or neither. The delay uses half-rate stereo PCM16 storage with analysis/reconstruction filtering and fractional reads; the reverb runs at full audio rate. The nominal audio rate is 44,118 Hz. This is original DSP, not a port of the stock algorithms.

## Panel guide

Use the physical positions, not the original printed effect labels. The adapter maps controls as follows (the direction and physical selector calibration still need a pedal test).

| Position | Function | Range / notes |
| --- | --- | --- |
| Top left | Delay time | Approximately 20 ms–1.2 s |
| Top centre | 9-position route selector | See routing table below |
| Top right | Reverb decay / feedback | Feedback coefficient 0.25–0.96, not a measured RT60 |
| Bottom left | Delay feedback | 0–0.95 |
| Bottom middle | Delay return | 0–100% gain |
| Bottom right | Reverb return | 0–100% gain |
| Left footswitch | Delay toggle | Green LED component, CC 80 transmitted on press |
| Right footswitch | Reverb toggle | Red LED component, CC 81 transmitted on press |

Both effects start off. With both off, expect dry audio (digital path, not a claim of relay bypass). Green indicates delay, red reverb, both LED components active when both effects are on.

## Route selector

| Physical positions | Signal path | Result |
| --- | --- | --- |
| 1–3 | Dry + delay → reverb | Echoes feed the space |
| 4–6 | Dry + reverb → delay | The reverb return feeds repeats |
| 7–9 | Delay and reverb in parallel | Each processes the dry input independently |

Each group of three is currently the same route; nine distinct algorithms are not implemented. Both effects must be enabled to hear the full routing difference. Switching route changes the processing order at a block boundary; it is not guaranteed click-free. Turning an effect off ramps its wet return down and stops admitting new signal to that engine, but its history continues to advance.

## Three starting points

After the recovery gates and successful dry audio check:

- **Short echo:** delay on, reverb off, time low, feedback below halfway, delay return low to moderate.
- **Echoes into space:** route 1–3, enable both effects, start with both returns low and raise gradually. Moderate delay feedback and reverb decay.
- **Wide ambient layers:** route 7–9; use a longer delay and cautiously increase reverb decay. Adjust wet returns independently.

The dry signal is additive with wet returns; loud input and high returns can saturate the output. Start monitoring quietly and avoid high feedback while checking stability.

## Bench console

The SDK USB CDC console exposes the following commands. Enter uppercase commands followed by Enter; use only one terminal for the console.

| Command | Action |
| --- | --- |
| A0 / A1 / A2 | Force delay→reverb, reverb→delay, parallel |
| K | Restore physical selector control |
| D | Toggle delay |
| V | Toggle reverb |
| P | Reset persistent timing counters |
| M | Report static memory, arena usage, full IRQ and callback peaks across routes |
| h | Show help |

The app reports `dual_ready`, effect enables and selected route. Timing budget is 69,631 timer ticks per nominal 128-frame block at 24 MHz (about 2.90 ms). `irq_deadline_hits`, `irq_late_since_reset` and `dsp_deadline_hits` should stay zero in every isolated bench test. Report sustained duration, USB activity, route and settings; a static RAM pass is not proof of real-time performance.

## Current limits

One delay algorithm and one FDN reverb. No tap tempo, stock effect banks, preset storage, reverse/pattern delays, shimmer, freeze, MIDI preset automation or exposed ping-pong/damping controls. Footswitch CCs are outgoing state notifications, not a documented incoming MIDI control map. No claim of equivalence to any commercial effect.

[Download, checksums and build record](https://github.com/zentreq/galactic-euphoria/blob/main/firmware/bench-901-920/README.md) · [Original source](https://github.com/zentreq/pocket-updater/tree/0622a2ae351c6ea1d9662ae6183f054e0073f348/build-only/galaxia-pro)
