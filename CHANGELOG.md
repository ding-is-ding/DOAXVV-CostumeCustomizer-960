# Release notes

## CC960 v0.1.0-preview — 960 slots for Costume Customizer v2.5.2

Jump between the original and expanded pages with **Ctrl+J** while the F3 clothing menu is open. Each page still has 24 positions. The additional 480 slots start empty.

### Changes

- Expanded Common, Honoka and Marie from 20 to 40 pages across 11 categories.
- Extended cursor selection, saved pack lookup, icons and previews through slot 960.
- Added 20 range labels and extended folder creation in `update.bat`.
- Added a local builder that checks input files and produces an installation folder plus a five-file rollback archive.

### Verification

Offline tests simulated 2,880 cursor selections and 2,880 saved pack lookups across the three body types. They checked 63,360 icon and preview references, both suit branches for each body type and the contents of the rollback archive. The public builder reproduced all 1,465 files in the reference installation overlay byte for byte.

DOAXVV, the updater executable and third-party managers have not been tested in this preview. Start with a single pack in slot 481.

[Build and install](README.md#build-and-install) · [Rollback](docs/GUIDE.md#roll-back-to-480-slots) · [Credits](CREDITS.md)

Based on **KuroKaze78’s** [Costume Customizer v2.5.2 on LoversLab](https://www.loverslab.com/files/file/7305-costume-customizer-framework-mod-v252-2282023/). CC960 uses independent version numbers.
