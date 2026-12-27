# Source, provenance and licenses

This is a distribution repository, not a build environment. Official source and reproducible build steps for these independently authored applications are available publicly at the precise commits below. No private research, device backups, OEM firmware or private data is distributed.

## Corresponding source form

| Component | Exact source |
| --- | --- |
| Galaxia Pro Lab app, arena, DSP, tests, staging/profile generator | [Public build-only source](https://github.com/zentreq/pocket-updater/tree/0622a2ae351c6ea1d9662ae6183f054e0073f348/build-only/galaxia-pro) |
| OCCEAN EBB app, core, ETHER DSP, tests and staging | [Public build-only source](https://github.com/zentreq/pocket-updater/tree/0622a2ae351c6ea1d9662ae6183f054e0073f348/build-only/occean-suite) |
| Build recipe, packer invocation and independent validation | [Workflow](https://github.com/zentreq/pocket-updater/blob/0622a2ae351c6ea1d9662ae6183f054e0073f348/.github/workflows/occean-native-build-only.yml) · [packaging source](https://github.com/zentreq/pocket-updater/tree/0622a2ae351c6ea1d9662ae6183f054e0073f348/build-only/galaxia-pro/package) |
| GalaxiaSDK runtime and tools (MPL-2.0) | [SDK 60820d5](https://github.com/dhilowitz/GalaxiaSDK/tree/60820d5780ee0cca42fa96f3a22906d60decc53b) |
| felucca-bsp (MPL-2.0, applicable third-party licenses) | [BSP cd76d43](https://github.com/hugelton/felucca-bsp/tree/cd76d43ab4b94d6da9a8f1f24f3f4446135196b7) |
| jl-uboot-tool (MIT) | [ROM tool adb3f18](https://github.com/kagaimiq/jl-uboot-tool/tree/adb3f18889e88ac512ce0a3c4d8cc3d3cb30696a) |

Galaxia Pro Lab uses a generated modified copy of the MPL-2.0 SDK runtime; original SDK runtime [gx_runtime.c](https://github.com/dhilowitz/GalaxiaSDK/blob/60820d5780ee0cca42fa96f3a22906d60decc53b/runtime/gx_runtime.c) plus [profile_runtime.py](https://github.com/zentreq/pocket-updater/tree/0622a2ae351c6ea1d9662ae6183f054e0073f348/build-only/galaxia-pro/sdk/profile_runtime.py) and [stage-sdk.sh](https://github.com/zentreq/pocket-updater/tree/0622a2ae351c6ea1d9662ae6183f054e0073f348/build-only/galaxia-pro/stage-sdk.sh) reproduce the complete modified source exactly. Its MPL notices remain intact. EBB includes the unmodified pinned SDK runtime; both apps use the pinned loader and public JieLi AC79 SDK (Apache-2.0) configuration and boot blobs. The packer extracts those blobs from a reviewed pinned public SDK example; it verifies their expected hashes, not a private or stock M-VAVE image. Firmware compilation and FWSC packaging are performed only in Pocket Updater's separate build-only pipeline.

Original OCCEAN application source is MIT. MPL-covered source/files remain MPL-2.0, and Apache-covered components retain Apache-2.0; see [license texts and copyright notices](firmware/bench-901-920/licenses/). The SDK's and BSP's own notices credit the upstream authors and third-party components. No new license is asserted over upstream material. This independent project is unofficial.

## Build evidence

- Public source revision: `0622a2ae351c6ea1d9662ae6183f054e0073f348`.
- [CI run 52177647599](https://github.com/zentreq/pocket-updater/actions/runs/52177647599).
- SDK-tested JieLi Linux toolchain archive SHA-256: `a1545cddbc451a06bac43eb5cd96d831470c42a97c5c0b1f98879a20fc7647bd`.
- Public SDK fixture: [45d8396/reverb.fwsc](https://github.com/dhilowitz/GalaxiaSDK/blob/45d83961646602954565695eb312f4708be60823/firmware/reverb.fwsc), SHA-256 `de31580dad0dd51557cd2ef06fe322db33d6e898bdf32f07aede52b9a7c3f4b9`.
- [Validation manifests and package checksums](firmware/bench-901-920/README.md). Offline pass only; no physical validation.

The manuals describe this exact source revision and current adapter. For future releases update the manuals and source correspondence with the exact output digest and build ID.
