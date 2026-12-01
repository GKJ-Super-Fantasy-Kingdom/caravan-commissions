# Current release

- Status — Local package verified.
- Package — CaravanCommissions 0.1.7
- Game — Super Fantasy Kingdom 0.8.071
- ZIP filename — CaravanCommissions-0.1.7.zip
- ZIP SHA-256 — 6bd7b63a5a87abfc5c74f4171e37068cf09f9089c215892ddeaeeaaf0494b32a
- DLL SHA-256 — c539b439dcf14a161e77c716f94b5cb33acc46e90187ac208c4fc591dc51219f
- Verified on — 2026-12-01
- Evidence scope — Installed game checks, package verification and managed-code equivalence with the live-tested candidate.

## Build and package inputs

- [Build project](../../CaravanCommissions.csproj), [package recipe](../../package.py), [manifest](../../thunderstore/manifest.json), [player guide](../../thunderstore/README.md), and [icon](../../thunderstore/icon.png).
- Source revision 32738d8ac2cfb59532363516a331a19ab7407ea2. The package was built from an isolated clean revision against Steam build 27039786 and the BepInEx 5 loader.

## Verification

- Checked manifest, plugin name and version, archive member inventory, icon, README and license bytes.
- Compared the release DLL with the candidate. Managed signatures, method bodies, exception handlers, dependency references, and embedded resources matched after allowing for version metadata.
- The prior-version DLL loaded in the combined Human and Undead gameplay and Continue checks.
