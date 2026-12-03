# Third-party resources

This repository preserves the complete dependency resource snapshot from the Filmcraft 0.1.1 distribution under `external-skills/`. Filmcraft 0.1.6 bundles those resources under `plugins/filmcraft/skills/`. See the [package notices](plugins/filmcraft/THIRD_PARTY_NOTICES.md) for the workbench packaging adjustment. Each resource retains its original license and attribution.

## Video Shotcraft

- Upstream: https://github.com/Vincentwei1021/video-shotcraft
- Author named by the upstream license: Wei Yihao, copyright 2026.
- Code and documentation: Apache-2.0; see [the preserved license](external-skills/video-shotcraft/LICENSE).
- Complete local dependency snapshot: [external-skills/video-shotcraft](external-skills/video-shotcraft).
- Audio and other media are subject to their own terms, as stated by the upstream README.
- BGM records: [assets/audio/ATTRIBUTION.md](external-skills/video-shotcraft/assets/audio/ATTRIBUTION.md).
- Historical template SFX records: [template/public/audio/ATTRIBUTION.md](external-skills/video-shotcraft/template/public/audio/ATTRIBUTION.md).
- Shot-reference attribution: [references/shots/ATTRIBUTION.md](external-skills/video-shotcraft/references/shots/ATTRIBUTION.md).

Some historical audio records explicitly report incomplete provenance. Keeping those files does not assert that their license has been independently verified. Check the recorded sources and applicable licenses for the intended publication. Mixkit maintains its [licenses](https://mixkit.co/license/) and [user terms](https://mixkit.co/terms/) separately from this repository. Remotion also has its own runtime license.

## MotionHarness

- The local authoring wrapper is preserved in [external-skills/motionharness](external-skills/motionharness).
- The original reference-only official guide snapshot is preserved in [reference-snapshots/motionharness-official-guide](reference-snapshots/motionharness-official-guide).
- No separate license file was present in those documentation snapshots; the root MIT license does not purport to grant rights to MotionHarness or its official documentation.
- The executable runtime is installed separately. Resolve current official authoring guides through `mh skill`; cached paths and API versions can change.

Original provenance is retained in [DISTRIBUTION-MANIFEST.json](DISTRIBUTION-MANIFEST.json). Repository-relative payload hashes are recorded in [DEPENDENCIES.lock.json](DEPENDENCIES.lock.json).
