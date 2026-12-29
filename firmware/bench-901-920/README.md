# Bench firmware downloads — 901 / 920

**Offline validated; EBB 920 has initial user-reported playback. Neither build is fully hardware-qualified.** Read the [recovery and qualification requirements](../../manuals/Installation-and-Recovery.md) first. Do not install these packages until the backup and independent cold recovery gates are satisfied on your own test unit.

| Firmware | Update identity | Raw application bytes | FWSC bytes |
| --- | --- | ---: | ---: |
| [Galaxia-Pro-Lab-901-UNTESTED.fwsc](Galaxia-Pro-Lab-901-UNTESTED.fwsc) | SDK-Galaxia_901 | 27,568 | 610,700 |
| [OCCEAN-EBB-Lab-920-UNTESTED.fwsc](OCCEAN-EBB-Lab-920-UNTESTED.fwsc) | SDK-Galaxia_920 | 33,684 | 610,700 |

[Direct Pro Lab download](https://github.com/zentreq/galactic-euphoria/raw/refs/heads/main/firmware/bench-901-920/Galaxia-Pro-Lab-901-UNTESTED.fwsc) · [Direct EBB download](https://github.com/zentreq/galactic-euphoria/raw/refs/heads/main/firmware/bench-901-920/OCCEAN-EBB-Lab-920-UNTESTED.fwsc)

## Verify

```text
f11733172651c6738e55ca86a9f8c05b55368d79972ed32ed6c3a42c5835e389  Galaxia-Pro-Lab-901-UNTESTED.fwsc
3f8ba981f86841e90dce54e65342bf172d0e41b9016659941726fe164eeb8a8b  OCCEAN-EBB-Lab-920-UNTESTED.fwsc
```

[SHA256SUMS](SHA256SUMS) · [Pro Lab manifest](Galaxia-Pro-Lab-901-MANIFEST.json) · [EBB manifest](OCCEAN-EBB-920-MANIFEST.json) · [offline validation log](fwsc-validation.log)

CI [52177647599](https://github.com/zentreq/pocket-updater/actions/runs/52177647599) built both apps in Pocket Updater using the pinned GalaxiaSDK toolchain; verified native ELF machine ID, app identity, canonical UFW geometry, loader and public SDK blobs, member and directory CRCs, exact native app extraction, and SDK package admission. Repackaging twice produced identical bytes. Negative controls rejected wrong identity, altered padding/payload, and truncation. Distribution files were independently rechecked against the original Actions artifact and the full expected package digests.

On 29 December 2026 a tester reported installing OCCEAN EBB 920 successfully and hearing some delay/reverb effects; some positions appeared inactive. This is initial user-reported playback only. Per-position control, stereo, callback timing and recovery results remain open; Pro Lab 901 remains hardware unverified. The EBB filename and bytes are unchanged for traceability. Follow the [EBB listening worksheet](../../manuals/OCCEAN-EBB.md#48-check-every-mode--listening-worksheet). The linked [source and license information](../../SOURCE.md) identifies source form and reconstruction recipe for the executables. The license texts and notices are next to these downloads in [licenses](licenses/).

Current FWSCs are test candidates, not a stable public release. Future qualified versions should receive new distinct versioned download paths and evidence; never silently replace the bytes at these paths.
