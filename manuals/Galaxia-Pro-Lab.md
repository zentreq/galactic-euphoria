# 3. Galaxia Pro Lab

Build 901 · USB product `Galaxia Pro Lab` · update identity `SDK-Galaxia_901`

> Bench candidate. Offline DSP, native link and FWSC checks passed; boot, audio, control response, noise, USB and sustained real-time performance have not yet been verified on hardware. Read [2. Installation and recovery](Installation-and-Recovery.md) before attempting a test.

## 3.1 Two independent spaces

Galaxia Pro Lab is one stereo delay and one stereo eight-line FDN reverb. Use either one alone, run the two in series, or let both process the incoming signal in parallel. The dry path remains present. The delay uses half-rate stereo PCM16 storage with analysis/reconstruction filtering and fractional reads; reverb runs at full audio rate (nominal 44,118 Hz). This is original DSP, not a port of factory algorithms.

## 3.2 Find the controls

![Galaxia factory front panel, numbered physical controls.](assets/v3/galaxia-front.png)

[SVG source](assets/v3/galaxia-front.svg)

On Elemental Pro, the identical numbers refer to the purple pedal in [1. Hardware at a glance](Hardware.md#12-elemental-pro--front-panel). **Follow the numbers, not the stock effect inscriptions.** Control direction and physical selector calibration still need a pedal test.

| No. | Firmware control | What it changes |
|---:|---|---|
| 1 | **TIME** | Delay time, approximately 20 ms–1.2 s |
| 2 | **ROUTE** | Select signal order; nine positions in three groups |
| 3 | **DECAY** | Reverb feedback coefficient 0.25–0.96 (not a measured RT60) |
| 4 | **FEEDBACK** | Delay feedback, 0–0.95 |
| 5 | **DELAY RETURN** | Delay wet return gain, 0–100% |
| 6 | **REVERB RETURN** | Reverb wet return gain, 0–100% |
| 11 | **LED** | Green component = delay; red = reverb; both when both enabled |
| 12 | **DELAY** | Press to toggle delay; transmits CC 80 on press |
| 13 | **REVERB** | Press to toggle reverb; transmits CC 81 on press |

Both effects start off. With both off, expect a dry digital audio path, not a claim of relay bypass. Turning an effect off ramps its wet return down and stops admitting new signal to that engine, while its history continues to advance.

## 3.3 First sound — short echo

![Three visual steps: turn Time 1, keep Feedback 4 low, then press footswitch 12.](assets/v3/pro-short-echo.png)

[SVG source](assets/v3/pro-short-echo.svg)

1. After recovery is qualified and dry audio is verified, turn **FEEDBACK (4)** low. Set **TIME (1)** near its short end and **DELAY RETURN (5)** low.
2. Press **DELAY (12)**. The green LED component should illuminate. Keep **REVERB (13)** off.
3. Play a short phrase. Increase delay return until you can hear the repeats clearly; move TIME slowly and listen. Add feedback cautiously.
4. Press DELAY again to return to dry audio.

**Try it:** play spaced single notes. A short time gives closely spaced repeats; a longer time separates them. If calibration differs from the intended mapping, stop and log the actual knob positions.

## 3.4 Choose how the engines meet

![Three signal routes showing dry signal plus both wet returns, grouped selector positions 1–3, 4–6 and 7–9.](assets/v3/pro-routing.png)

[SVG source](assets/v3/pro-routing.svg)

| ROUTE (2) | Processing path | Listen for |
|---|---|---|
| 1–3 | Dry + delay → reverb | Echoes entering the space |
| 4–6 | Dry + reverb → delay | Space returning in repeats |
| 7–9 | Parallel; both process dry independently | Separate overlapping layers |

The selector groups represent three routes, not nine algorithms. The firmware changes processing order at a block boundary; switching may not be click-free. Both engines must be enabled to hear the full routing difference.

## 3.5 Two tasks for ambient layers

### Echoes into space

1. Set **ROUTE (2)** to 1–3 and engage DELAY and REVERB (12, 13).
2. Keep FEEDBACK (4) and DECAY (3) moderate. Start DELAY RETURN (5) and REVERB RETURN (6) low.
3. Play briefly, then raise REVERB RETURN. Listen to the echoes spreading into the tail.

### Wide parallel layers

1. Reduce both returns, then move ROUTE to 7–9.
2. Try a longer TIME (1) and gradually increase DECAY (3).
3. Balance the two returns independently; compare with one engine disabled.

The dry signal is additive with wet returns. Loud input and high returns can saturate the output. Start monitoring quietly; avoid high feedback while checking stability.

## 3.6 Bench console

The SDK USB CDC console exposes the commands below. Enter uppercase commands followed by Enter; use only one terminal.

| Command | Action |
|---|---|
| A0 / A1 / A2 | Force delay→reverb, reverb→delay, parallel |
| K | Restore physical selector control |
| D | Toggle delay |
| V | Toggle reverb |
| P | Reset persistent timing counters |
| M | Report static memory, arena usage, full IRQ and callback peaks across routes |
| h | Show help |

The app reports `dual_ready`, effect enables and selected route. Timing budget: 69,631 timer ticks per nominal 128-frame block at 24 MHz (about 2.90 ms). `irq_deadline_hits`, `irq_late_since_reset` and `dsp_deadline_hits` should stay zero in every isolated bench test. Report sustained duration, USB activity, route and settings; a static RAM pass is not proof of real-time performance.

## 3.7 Current limits

One delay algorithm and one FDN reverb. No tap tempo, stock effect banks, preset storage, reverse/pattern delays, shimmer, freeze, MIDI preset automation or exposed ping-pong/damping controls. Footswitch CCs are outgoing state notifications, not a documented incoming MIDI control map. No claim of equivalence to any commercial effect.

[← 2. Installation and recovery](Installation-and-Recovery.md) · [4. OCCEAN EBB →](OCCEAN-EBB.md) · [Download, checksums and build record](../firmware/bench-901-920/README.md) · [Original source](https://github.com/zentreq/pocket-updater/tree/0622a2ae351c6ea1d9662ae6183f054e0073f348/build-only/galaxia-pro)
