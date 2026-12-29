# 4. OCCEAN EBB — play guide

Build **920** · USB product `Galaxia EBB Lab` · update identity `SDK-Galaxia_920`

> **First hardware feedback, 29 December 2026:** a tester reports that EBB 920 runs on their pedal and audible delay/reverb effects are present. Some positions appeared to do little or nothing. Individual mode, control, stereo, recovery and real-time qualifications remain open. The recipes below are derived from the exact 920 source, not claimed as listening-tested presets. Do not treat this as a qualified release. Read [2. Installation and recovery](Installation-and-Recovery.md).

> **A separate candidate is available:** [921 texture and freeze guide](OCCEAN-EBB-921.md). This page continues to describe 920 only; 920 remains unchanged.

## 4.1 Two channels, one moment

EBB continuously remembers the sound that just happened. Press CAPTURE to turn the last part of this history into a repeating fragment. The second channel adds echo, space or wash to the incoming sound or the captured loop.

- **Loop:** press the right footswitch to catch the past; press again to release.
- **Wet:** press the left footswitch to hear echo, space or wash.
- **Cross:** link the two engines; turn it down for clean, independent channels.

Both channels are parallel returns; dry audio remains present. There is no global dry mute, saved preset or independent wet-only output in 920. You do not need a computer for the exercises below.

## 4.2 Find the controls

![Galaxia factory front panel with numbered positions.](assets/v3/galaxia-front.png)

[SVG source](assets/v3/galaxia-front.svg) · [Elemental Pro reference](Hardware.md#12-elemental-pro--front-panel)

For these exercises, `0` means fully counterclockwise, `100` fully clockwise and `50` the middle of the usable sweep. Percentages are approximate starting positions, not measured ADC values. The factory inscriptions describe stock firmware, not EBB.

| No. | Galaxia inscription | EBB control | Turn clockwise to… |
|---:|---|---|---|
| 1 | DECAY | **LENGTH** | capture a longer slice (2.9 ms to 2.23 s; applied on next capture) |
| 2 | effect names | **RATE / MODE** | select one of nine combinations (see 4.4) |
| 3 | MIX | **WET RETURN** | raise the echo/reverb return |
| 4 | TONE | **LOOP RETURN** | raise the captured loop |
| 5 | LEND | **ECHO TIME** | lengthen the echo (25–350 ms; also affects Wash) |
| 6 | MOD | **CROSS** | increase interaction between the two engines |
| 11 | status LED | green = wet, red = captured | both components indicate both channels active |
| 12 | ON/OFF | **WET** | tap once to toggle; starts off |
| 13 | HOLD | **CAPTURE** | tap once to latch or release the recent audio |

No long press is needed in 920. Green and red are source-defined LED intentions; report any different hardware behavior. The loop records even while its return is zero. WET starts off at power-on and its return is muted until enabled, even if MIX is turned up.

## 4.3 First sound in 30 seconds

### A. Hear the wet channel alone

1. Set **CROSS (6) = 0**, **LOOP RETURN (4) = 0**, **WET RETURN (3) = 25**.
2. Select position **1 — Echo** and set **ECHO TIME (5) = 70** (about 253 ms).
3. Tap **WET (12)** once from power-on (green component should turn on). Play a single short note and stop.
4. Raise WET RETURN to 60 slowly. You should hear distinct repeats after the dry note. Turn ECHO TIME down and listen again.

If green is on and no echo is heard, go to 4.8 before trying a new firmware.

### B. Catch the sound that just happened

![Retrospective recording timeline: the recent interval before the capture press becomes the held loop.](assets/v3/ebb-retrospective.png)

[SVG source](assets/v3/ebb-retrospective.svg)

![Three visual steps: set Length 1, press Capture 13, turn Rate/Mode 2.](assets/v3/ebb-capture.png)

[SVG source](assets/v3/ebb-capture.svg)

1. Toggle WET off if it is on. Set **CROSS = 0**, **LENGTH (1) = 50**, **LOOP RETURN (4) = 60**, and selector **1**.
2. Play two or three different notes for at least 2 seconds. While the last note is still audible, **tap CAPTURE (13)**. Stop playing.
3. You should hear approximately the last 1.1 seconds cycling (red LED component). Turn selector to **4** for reverse, then **7** for half-speed. Use a short phrase with a clear attack and changing notes; a held drone hides reversal.
4. Tap CAPTURE again to release. New history starts immediately. Play again **before** tapping to capture a replacement.

Turning LENGTH while a loop is held does not resize it. If you wait in silence before capturing, you capture silence. There is no undo.

## 4.4 The nine positions

The center selector does **not** contain nine independent wet effects. It is a 3 × 3 matrix: columns select the wet processing; rows select the loop playback character. Positions are numbered in the expected counterclockwise-to-clockwise order; factory names are a navigation aid, not effect names or confirmed ADC calibration.

| Loop character ↓ / wet sound → | Echo | Space | Wash |
|---|---|---|---|
| Forward (original pitch) | **1** ROOM | **2** HALL | **3** PLATE |
| Reverse (original pitch) | **4** SPRING | **5** SHIMMER | **6** CLOUD |
| Half-speed (octave down) | **7** BLOOM | **8** SWELL | **9** LOFI |

- **Echo:** damped repeats; ECHO TIME changes repeat spacing.
- **Space:** four-line ETHER feedback reverb; ECHO TIME does **not** change the reverb time in this mode.
- **Wash:** echo feeds ETHER reverb; ECHO TIME changes the spacing of the input repeats, not decay.
- **Forward / Reverse / Half-speed:** you must capture audio and raise LOOP RETURN to hear these differences. With no capture, 1/4/7, 2/5/8 and 3/6/9 are respectively equivalent on the wet side.

## 4.5 Sound recipes

Start each recipe with quiet monitoring. Set the knobs in the order shown, then play and use the footswitches. Confirm LED state rather than counting taps across recipes. If a loop is already held, release it before capturing fresh material.

### 4.5.1 Short-wave fragment — stuttering loop

**Use:** a small repeated shard, not an automatic sequencer.

1. Wet OFF; CROSS 0. Selector **1**. Set LENGTH **5–12** (roughly 0.11–0.27 s).
2. LOOP RETURN **50–75**. Play a pluck or chopped chord, tap CAPTURE immediately while sound is present.
3. Stop playing and listen. Toggle to **4** to reverse the fragment or **7** to slow it down.
4. Release, adjust LENGTH, and capture again for a different rhythmic repeat.

### 4.5.2 Backwards shadow — reverse loop with space

1. CROSS 0; LENGTH **55**, LOOP RETURN **65**, WET RETURN **35**; selector **5**.
2. Play a phrase with distinct attacks. Tap CAPTURE before the final note dies out.
3. With the reverse loop audible, enable WET.
4. Bring CROSS toward **50** slowly so the loop enters the space. Raise WET RETURN to taste.
5. Turn LOOP RETURN down to hear more of the reverberated return. Release the loop to return to incoming audio.

### 4.5.3 Lower world — slowed octave texture

1. WET off, CROSS 0; selector **7**, LENGTH **65**, LOOP RETURN **60**.
2. Play a recognizable note sequence, tap CAPTURE. Stop playing. The captured phrase should run at half speed and about an octave down.
3. Select **9**, ECHO TIME **65**, WET RETURN **45**; enable WET.
4. Raise CROSS **35–55** and listen for the lower loop in the echo-fed reverb. Adjust ECHO TIME while it runs.

### 4.5.4 Trails without a loop — live space / wash

1. Release any loop; LOOP RETURN 0, CROSS 0. WET RETURN **55**, ECHO TIME **70**.
2. Select **2**, enable WET. Play a chord and leave time for its tail.
3. Select **3**, play the same chord. The echo into the space should become more pronounced.
4. While in position 3, move ECHO TIME between **20** and **90**. In position 2, the same knob will have no intended effect on the audible room.

### 4.5.5 Re-capture an atmosphere — two-channel experiment

1. No held loop. Select **3**, WET on, WET RETURN **55**, ECHO TIME **70**.
2. Set LENGTH **90**, LOOP RETURN **60**, CROSS **60**. Play a soft chord and let the wet tail bloom.
3. While the tail is still audible, tap CAPTURE. The recording includes a blend of dry and previous wet samples.
4. Select **6** for a reversed texture or **9** to slow it. Adjust CROSS and WET RETURN gently. The loop can feed the wet engine in turn.
5. Release the loop, lower CROSS and repeat to hear the difference. Even with WET off, internal processing and cross coupling can continue.

These are EBB-specific ways to explore captured sound and spatial interaction, not reproductions of another pedal's effects.

## 4.6 Grain texture and bench console

The grain reader is **not selectable from the physical panel in 920**. It requires the bench console; USB connection and commands have not been independently confirmed on hardware in the first feedback.

| Command | Action |
|---|---|
| G | Toggle grain reader (held loop required); up to six overlapping readers, fixed console-selected size, density, position, scatter and spread |
| C | Clear held capture and rolling history; recording restarts |
| M | Report held/wet/grain state, engine bytes, callback counters and peak timing |
| P | Reset callback counters |
| h | Show help |

Try: follow 4.3 B, lower LOOP RETURN, send G via the bench console and slowly raise the loop return. Send G again to leave grain mode.

`callback_budget_ticks` corresponds to the nominal 128-frame, ~2.90 ms block. `callback_deadline_hits` should stay zero; this measures the app callback, not the entire SDK interrupt. The 54,560-byte static headroom is a linker result, not a measurement of runtime stack/CPU headroom.

## 4.7 What 920 can and cannot do

The inspiration is [Chase Bliss BAD MOOD](https://www.chasebliss.com/bad-mood): independent channels, unusual transformations of captured loops, evolving wet textures, clock coloration, inter-channel interaction and saturation. EBB is an independent DSP experiment on different hardware. It does not implement that pedal's six proprietary modes or its exact sound.

| Sound goal | Available in 920 | Next design work |
|---|---|---|
| Retrospective micro-loops | Straight, reverse, octave-down playback | Direct panel grain and slice access; rhythmic fragment patterns and textured scan |
| Unusual wet effects | Echo, FDN reverb, echo into reverb | Longer-lived feedback with bounded freeze, diffusion shape, independent pitched/sliced repeats |
| Colour / degraded radio-like textures | Core supports virtual clock, quantization, drive; **not mapped** to panel or console | Expose audibly useful colour controls; linked clock/transport experiments without changing physical codec rate |
| Interaction | Shared cross amount for recording, loop-to-wet and echo channel coupling | Separate routing/dynamic response, audible predictable starting points |
| Performance | Independent wet/capture toggles | Preserve those immediate gestures; discoverable secondary controls, no PC required for core effects |

The core also contains additional rates, overdub and ETHER hold, which 920 does not expose on the panel or console. Decay/feedback is fixed in the native adapter. There is no true global freeze, reactive slicing, clock sync, stored presets, MIDI parameter automation or global saturator. These are development targets, not promised features of this binary.

## 4.8 Check every mode — listening worksheet

Do this once before calling a mode inactive. Check the actual knob detents; do not rely on stock effect names. All results below are **expected** from source; record actual behavior separately.

**Wet check:** release loop, LOOP RETURN 0, CROSS 0. WET on, WET RETURN 70, ECHO TIME 70. At each position play the same short note/chord and wait for its tail. **Loop check:** WET off, CROSS 0, LENGTH 55, LOOP RETURN 70. Play changing notes, capture once, stop playing; turn selector through all nine while keeping the same loop. Observe the LED and listen for direction/speed. For each column note `yes / subtle / none / glitch`.

| Selector | Wet expected | Loop expected | Actual wet | Actual loop |
|---|---|---|---|---|
| 1 | Echo | Forward | — | — |
| 2 | Space | Forward | — | — |
| 3 | Wash | Forward | — | — |
| 4 | Echo | Reverse | — | — |
| 5 | Space | Reverse | — | — |
| 6 | Wash | Reverse | — | — |
| 7 | Echo | Half | — | — |
| 8 | Space | Half | — | — |
| 9 | Wash | Half | — | — |

If a position seems ineffective:

- No green component? Toggle WET on and raise knob 3.
- No red component? Play first, tap CAPTURE once while the audio is still in the rolling history, and raise knob 4.
- Reverse seems unchanged? Use a changing phrase, not a sustained note. Half-speed is easiest to hear with a familiar pitch.
- LENGTH or ECHO TIME seems inactive? LENGTH only applies on next capture. ECHO TIME is intentionally inactive for audible Space at CROSS 0. There are also only three wet algorithms in 920.
- Wet sounds too quiet? The dry signal remains present and the output uses normalized summing. The diffuse reverb may be much quieter than the dry attack. Raise the appropriate return slowly; stop if there is harsh distortion, dropouts, or output becomes unpredictable.
- Wrong effect or selector detent? Report position, stock inscription, actual sound, red/green LED, mono or stereo, and whether a loop was held. If available, send console M; its selector field is zero-based (0–8). Do not assume the detent mapping is hardware-confirmed.

A working boot and audible effects are useful evidence, but do not prove all modes or operating conditions. Preserve the 920 binary as the baseline for comparison.

[← 3. Galaxia Pro Lab](Galaxia-Pro-Lab.md) · [5. Downloads and verification →](../firmware/bench-901-920/README.md) · [Exact 920 source](https://github.com/zentreq/pocket-updater/tree/0622a2ae351c6ea1d9662ae6183f054e0073f348/build-only/occean-suite/ebb)
