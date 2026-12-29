# 4C. OCCEAN EBB — reactive slices and rhythm

Build **922** · USB product `Galaxia EBB Lab 922` · update identity `SDK-Galaxia_922`

**Experimental firmware: native build and offline FWSC validation passed, physical hardware untested.** Keep the owner-reported working 920 as a fallback; 921 remains its separate texture/freeze candidate. Read [Installation and recovery](Installation-and-Recovery.md) before writing any firmware.

[Download 922 FWSC](../firmware/bench-922/OCCEAN-EBB-Lab-922-UNTESTED.fwsc) · [Native binaries, checksums and evidence](../firmware/bench-922/README.md) · [921 guide](OCCEAN-EBB-921.md)

## 4C.1 Three pages, one pedal

921's independent loop and wet engines, granular blend, drive, clock/crush, decay and wet freeze all remain. 922 adds a third bank with live-input reactive slice triggering, four rhythmic patterns, a 45–240 BPM clock and an independent playback multiplier.

A **short tap** takes effect on release. Hold the **right** footswitch 0.6 seconds, release, then repeat to cycle **Play → Texture → Rhythm → Play**. A long right hold no longer toggles just two pages. It never captures or releases a loop. Hold the **left** 0.6 seconds to freeze/unfreeze wet history; a short left tap toggles wet and turning it off cancels freeze.

### Play — default after power-on

![Play page physical knob and switch map](assets/v5/ebb-922-play.png)

[Transparent SVG](assets/v5/ebb-922-play.svg)

### Texture — hold right once from Play

![Texture page with size, blend, drive, decay and clock/crush](assets/v5/ebb-922-texture.png)

[Transparent SVG](assets/v5/ebb-922-texture.svg)

### Rhythm — hold right again from Texture

![Rhythm page with slices, pattern, reaction, BPM and transport](assets/v5/ebb-922-rhythm.png)

[Transparent SVG](assets/v5/ebb-922-rhythm.svg)

| No. / factory Galaxia | Play | Texture | Rhythm |
|---|---|---|---|
| 1 DECAY | Length | Grain size | Slice count |
| 2 selector | Rate / mode | Rate / mode | Rate / mode |
| 3 MIX | Wet return | Grain blend | Pattern |
| 4 TONE | Loop return | Drive | React |
| 5 LEND | Echo time | Decay / feedback | Tempo |
| 6 MOD | Cross | Clock + crush | Transport |

The physical panel is shown in [Hardware at a glance](Hardware.md#11-galaxia--front-panel). Factory labels identify the knobs; percentages below are approximate clockwise sweep, from 0 (fully counterclockwise) to 100 (fully clockwise). Selector detents and LED mapping still need hardware verification.

| Red LED | Page |
|---|---|
| Steady base state | Play |
| One brief pulse/dip | Texture |
| Two quick pulses/dips | Rhythm |

Red on means a held loop, off means recording; a page marker temporarily inverts red. Green on means wet enabled, pulsing means frozen. No separate sequencer step LED.

### Knob pickup

Each bank keeps its values while inactive. After changing pages, turn a physical knob **through the saved value** before its software value changes. The selector is always live. At power-on Play takes physical knob readings; Texture starts at 34 / 0 / 0 / 50 / 0; Rhythm starts at 50 / 0 / 50 / 39 / 50 (numbers refer to knobs 1 / 3 / 4 / 5 / 6). No power-cycle persistence. If a pot seems stuck, move through its stored value. The pickup window is ±24 ADC codes.

## 4C.2 Find a selector position

| Loop row / wet column | Echo | Space | Haze |
|---|---|---|---|
| Forward | 1 ROOM | 2 HALL | 3 PLATE |
| Reverse | 4 SPRING | 5 SHIMMER | 6 CLOUD |
| Half-speed (~octave down) | 7 BLOOM | 8 SWELL | 9 LOFI |

The rows only affect a held loop. Wet columns are equivalent within each set of three positions unless a loop feeds them. Haze is an original two-head octave-coloured wash with ETHER reverb, not a polyphonic pitch shifter. Freeze sustains the wet history with bounded feedback rather than holding the loop or guaranteeing infinite tails. For 921 effects, see the [texture and freeze recipes](OCCEAN-EBB-921.md#4b5-sound-recipes); remember that in 922 right-hold cycles three pages rather than two.

## 4C.3 Rhythm controls

### SLICES — knob 1

Partitions the captured stereo window into equal contiguous slices. Changes immediately without recapturing. It does **not** locate transients within the recorded audio.

| Target | Try |
|---|---:|
| 2 slices | 12% |
| 4 slices | 37% |
| 8 slices | 62% |
| 16 slices | 87% |

### PATTERN — knob 3

Six approximately equal regions; select near the middle of a region to avoid boundaries.

| Pattern | Try | Result |
|---|---:|---|
| Free | 8% | Continuous 921-style playback; no rhythmic gate or reaction |
| Grid | 25% | Advance a slice every sixteenth note |
| Sync | 42% | Forward slice progression with skipped steps |
| Stutter | 58% | Re-trigger a slice three times, rest on fourth step; four groups traverse the capture |
| Scatter | 75% | Fixed reordered slice sequence and rests |
| Reactive | 92% | Start one slice, then wait for dry-input attacks; each new attack advances the slice for one step |

![Four 16-step rhythmic masks, audible slices and rests](assets/v5/ebb-922-patterns.png)

[Transparent SVG](assets/v5/ebb-922-patterns.svg)

A slice loops within its own bounds for the duration of a step; this is not pitch-preserving beat matching. On slice changes a short crossfade and taper reduce discontinuities. The grid consists of sixteen sixteenths (four quarters); shape changes reset the clock, while tempo changes keep phase. The patterns gate the **loop**; the dry and separate wet signal may remain audible during rests.

### REACT — knob 4

Sensitivity to new dry stereo input attacks. Turn all the way down to disable. Raising the control lowers the onset threshold. In Grid, Sync, Stutter and Scatter, a new attack immediately selects the next slice until the next clock step, without restarting clock phase.

Reactive has no automatic slice advances; after the initial slice, new attacks open the loop gate for one sixteenth. Play detached notes or taps, and leave pauses. Continuous/sustained sound does not repeatedly trigger. The onset detector uses fast/slow envelope followers and an 80 ms refractory interval, not audio beat analysis or instrument-specific note recognition.

### TEMPO — knob 5

| Setting | Approx. tempo | Sixteenth duration |
|---|---:|---:|
| 0% | 45 BPM | 333 ms |
| 23% | 90 BPM | 167 ms |
| 39% | 120 BPM | 125 ms |
| 69% | 180 BPM | 83 ms |
| 100% | 240 BPM | 62.5 ms |

Tempo is counted from audio samples; no external sync, tap tempo, or automatic source tempo detection in 922.

### TRANSPORT — knob 6

Relative playback multiplier; affects the held loop and newly spawned grains even in Free. The selector still sets forward, reverse or half-speed.

| Setting | Read speed multiplier |
|---|---|
| 0% | 0.25× |
| 17% | about 0.5× |
| 50% | 1× |
| 75% | about 1.5× |
| 100% | 2× |

Example: selector 7 half-speed × Transport 0.5 = quarter-speed. This changes pitch and duration together, not a time stretch. Grains already playing keep the rate at which they spawned; new grains use the new rate.

## 4C.4 All three timing controls are independent

| Control | What it changes | What it doesn't |
|---|---|---|
| Rhythm TEMPO | Slice-step timing | Source-read rate or codec rate |
| Rhythm TRANSPORT | Held-loop read pitch/speed and new grains | Grid BPM or virtual colour clock |
| Texture CLOCK + CRUSH | Sample-and-hold and quantization of wet/loop returns | Grid BPM, read transport, physical codec |

Clock/crush remains linked as in 921; no actual hardware clock changes and no separate left/right clock controls. Tonal degradation may obscure slice attacks; first learn the controls with colour and grain blend at zero.

## 4C.5 Recipes

Start with low monitoring. The recipes assume fresh settings or reacquired remembered values. After each exercise, tap right to release the loop if held. Set Rhythm pattern Free, React 0, transport 50% to return to ordinary loop playback; lower Texture grain blend/drive/clock to restore clean returns.

### A. Sliced rhythm

1. Play: WET off, CROSS 0, LENGTH 90, LOOP RETURN 65, selector 1. Play a changing 2-second phrase; tap/release right immediately to capture.
2. Hold/release right twice (Play → Texture → Rhythm). Set **SLICES 62** after crossing 50; **PATTERN 25 (Grid)** after picking up at 0.
3. Pick up **REACT** at 50 and turn to 0 so playing does not distract from the rhythm.
4. **TEMPO 39** (120 BPM), **TRANSPORT 50** (unity). Listen to the repetitive slices. Turn PATTERN 42 for Sync, 58 for Stutter and 75 for Scatter.
5. Turn TEMPO 69 and compare faster steps. Change TRANSPORT 17 for slower, lower-pitched fragments while the beat stays the same.

### B. Reactive micro-looper

![Five visual steps: catch phrase, open Rhythm, select Reactive, set sensitivity and play new notes](assets/v5/ebb-922-reactive.png)

[Transparent SVG](assets/v5/ebb-922-reactive.svg)

1. Play: WET off, CROSS 0, LENGTH 80, LOOP RETURN 65, selector 1. Play a phrase with varied notes and attacks, then tap right to capture.
2. Hold/release right twice to Rhythm. Set SLICES 62 (8), PATTERN 92 (Reactive), TEMPO 23 (90 BPM), TRANSPORT 50.
3. Set REACT 50–75, after crossing its saved value. Stop and wait for the initial slice to finish.
4. Play a new short note or muted string attack and pause. Each new attack should advance the slice and open the loop for roughly 167 ms. Try stronger or weaker attacks; raise React if no trigger.
5. Choose 16 slices for smaller fragments, or 4 for larger ones. Try selector 4 (reverse) or 7 (half-speed). New attacks still advance through slice positions; direction changes the reading within each slice.
6. If you want React over a steady beat, switch Pattern to Sync (42) or Scatter (75), keeping React up.

### C. Slow transport over a fast grid

1. Capture a phrase as in A. Rhythm: SLICES 37, PATTERN 58, REACT 0, TEMPO 69 (180 BPM).
2. Move TRANSPORT from 50 to 17, then 0. Listen for lower/slower material within the same rhythmic grid.
3. Move TRANSPORT to 75 or 100; the captured sounds accelerate without speeding the tempo. Compare 1 versus 4 versus 7 on the physical selector.
4. For continuous rather than grid playback, set PATTERN 8 (Free). Transport stays active.

### D. Degraded independent clock

1. Begin with a captured Grid or Stutter loop; Rhythm TEMPO 39, TRANSPORT 50.
2. Hold right once to Play, then hold again to Texture. Pick up CLOCK + CRUSH at 0 (if first used) and raise to 45. Add DRIVE 20 if desired.
3. Hold once to Rhythm. Change TRANSPORT 17 or 75, keeping tempo fixed. Compare back at 50. CLOCK + CRUSH persists from Texture, including when moving the transport.
4. Return to Texture, lower CLOCK + CRUSH to 0 and listen to the unchanged transport/tempo relationship.

### E. Grain scatter and spatial tails

1. Start clean on Play, set LENGTH 85, LOOP RETURN 70, WET RETURN 35, CROSS 25, ECHO TIME 60, selector 3 (forward + Haze); tap right to capture and tap left to enable wet.
2. Hold right to Texture. Pick up GRAIN SIZE at 34 and turn to 20, GRAIN BLEND from 0 to 70. Grain voices born during patterned playback read within the current slice; old grains can overlap across slice changes.
3. Hold right to Rhythm: SLICES 62, PATTERN 75, TEMPO 39, REACT 30–60, TRANSPORT 50.
4. Play fresh attacks, and listen for shifted grain clusters over the Haze return. Hold left 0.6 s during an audible wet tail to latch freeze; hold again to release. Dry and wet can continue when the slice gate is closed.
5. Lower grain and cross if results become indistinct, and test again one effect at a time.

## 4C.6 Troubleshooting and test notes

- **No rhythmic changes:** capture audio (red base state on); on Play raise LOOP RETURN; on Rhythm set PATTERN outside Free. Wait until the physical knob crosses its stored value.
- **No reactive slice:** turn React above zero, use a current input attack while a loop is held, leave at least 80 ms between attacks. Reactive starts with a one-step burst then needs new attacks. Dry remains audible, so listen for the additional loop.
- **Pattern masked by wet:** turn wet off and CROSS to zero; turn grain blend down for the clearest temporal test.
- **Tempo seems not to change pitch:** that is intended. Adjust TRANSPORT separately. Tempo changes the repetition grid, not the sample-read speed.
- **Clip/dropout/freezing beyond expected:** turn monitoring down, release loop and wet freeze, lower returns; if persistent stop testing and record the actual condition.

Optional console `M`: control_page (0 Play, 1 Texture, 2 Rhythm), pickup_mask, rhythm_pattern (0–5), rhythm_slices, rhythm_bpm, transport_q10 (1024 = unity), rhythm_step (0–15), rhythm_slice (zero-based), rhythm_gate, reaction_hits, callback counters. `T` cycles pages; `G/F/C/P` retain grain toggle, freeze toggle, clear and timing reset. Reaction hits is cumulative since app startup. Report actual USB identity after update, selector positions, page LED response, rhythm/transport/clock observations, stereo/mono routes and callback deadline hits if console accessible.

**CI evidence:** native PI32v2 37,456-byte app; 388,080 bytes static RAM used, 54,288 free. Tests passed sample-clock step transitions, fixed masks and rest energy, dry-only transient triggering on both channels and sustain rejection, independence of tempo/read speed/colour, minimum capture and slice-local grain bounds, all-effects block/in-place parity and earlier 921 checks. Two clean native builds identical and FWSC checksums/target/structure validated. No added PCM buffers. Hardware processing time, sound, gestures, calibration, boot and recovery are unverified. Next work may include captured-onset boundary extraction, stochastic and evolving patterns, independently routable wet and loop clocks, external MIDI sync, and refined pitch-preserving stretching.

[922 build and checksums](../firmware/bench-922/README.md) · [Pocket Updater CI](https://github.com/zentreq/pocket-updater/actions/runs/52436404339) · [Estate Lake full archive](https://github.com/zentreq/estate-lake/tree/0c53b28f7d0ee52df23ef3f91a1025e2c087a6c3/firmware/occean-suite/ebb/artifacts/pocket-updater-fwsc-52436404339)
