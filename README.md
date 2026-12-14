# Costume Customizer 960 for DOAXVV

**960 mod-pack slots · 40 pages · 24 positions per page**

This unofficial expansion doubles the capacity of [KuroKaze78’s Costume Customizer v2.5.2 on LoversLab](https://www.loverslab.com/files/file/7305-costume-customizer-framework-mod-v252-2282023/) for *Dead or Alive Xtreme Venus Vacation*. The extra slots are empty, ready for your own packs.

## Download and install

**Choose one ZIP.** Both include the folder structure. You need a working DOAXVV 3DMigoto setup. You can skip Python and `update.bat` for both downloads.

| Your setup | Download | What it contains |
| --- | --- | --- |
| New installation | **[Full install](https://github.com/ding-is-ding/DOAXVV-CostumeCustomizer-960/releases/download/v0.1.0-preview/CC960-Full-Install.zip)** | The framework with all 960 empty slots, numbered 01–960 |
| Already using the 480-slot v2.5.2 framework | **[Upgrade from 480](https://github.com/ding-is-ding/DOAXVV-CostumeCustomizer-960/releases/download/v0.1.0-preview/CC960-Upgrade-from-480.zip)** | Five updated framework files, new labels, slots 481–960 and a rollback ZIP |

> [!WARNING]
> **Never merge the full install into an existing collection.** Its empty templates can overwrite the INIs in installed packs. Use the upgrade only if slots 481–960 are unused. For customised framework files, review the [compatibility checks](docs/GUIDE.md#compatibility-checks) first.

1. Close the game. If upgrading, back up `Common.ini`, `Honoka.ini`, `Marie.ini`, `Menu.ini`, `update.bat` and your saved `d3dx_user.ini` outside the game.
2. Extract the chosen ZIP outside the game. Drag its **Mods** folder into the **game folder containing `DOAX_VV.exe`**. Merge folders. Only the upgrade should replace files, and only the five framework files. Stop if asked to overwrite a numbered pack file.
3. Check for `Mods/Costumes/CostumeCustomizer/960/Common.ini`. Equip Takao or Dewa, press **F3**, then **Ctrl+J** on page 1. Look for **481–504** at the bottom. Press **Ctrl+J** again to return.

[All release assets and checksums](https://github.com/ding-is-ding/DOAXVV-CostumeCustomizer-960/releases/tag/v0.1.0-preview) · [Original framework archive](https://github.com/ding-is-ding/DOAXVV-CostumeCustomizer-960/releases/download/v0.1.0-preview/CostumeCostumiser.zip) · [Credits](CREDITS.md)

The original archive is the unmodified reference copy without numbered folders. Neither drag-and-drop download needs that separate archive. The full and original archives include the framework’s original updater executable and DLL.

> [!NOTE]
> **Preview build.** Offline checks passed for Common, Honoka and Marie across all 11 categories. In-game behaviour, performance and third-party mod managers still need testing.

## VirusTotal scan results

On 15 December 2026 (Sydney time), no reporting vendor flagged any of the three **v0.1.0-preview** release ZIPs. Each report links to the exact archive by SHA-256.

| Release file | Vendors that flagged the ZIP | VirusTotal |
| --- | ---: | --- |
| `CC960-Full-Install.zip` | **0 / 65** | [View report](https://www.virustotal.com/gui/file/ca82b4a9cdf06798c4c10077af9d69e153a9320d8634554fa86358af303def82/detection) |
| `CC960-Upgrade-from-480.zip` | **0 / 64** | [View report](https://www.virustotal.com/gui/file/abfeaba1f71c4662340efc38326b781192f2478a1d918a36cad699b0323dbd26/detection) |
| `CostumeCostumiser.zip` | **0 / 67** | [View report](https://www.virustotal.com/gui/file/2defbb52ec1af823ba4121b874b0d2538dc76e1fb960dc0c7797be8710069208/detection) |

One additional engine timed out on the full install. These results cover the ZIPs and do not establish that every file inside was scanned or is safe. Verdicts can change. You can [compare your download’s SHA-256](https://github.com/ding-is-ding/DOAXVV-CostumeCustomizer-960/releases/download/v0.1.0-preview/SHA256SUMS.txt) with the published checksums.

## Controls

| With the clothing menu open | Result |
| --- | --- |
| **Ctrl+J** | Jump 20 pages in the current category and wrap after page 40 |
| **Ctrl+1** through **Ctrl+0** | Select a category or advance one page in the active category |
| **Backtick** | Select presets or advance one preset page |
| **1–9, 0** while hovering over a tile | Choose options 1–10 |
| **Shift** plus **1–9, 0** | Choose options 11–20 where available |

| Starting page | After Ctrl+J | Press again |
| --- | --- | --- |
| 1 · 01–24 | 21 · 481–504 | 1 · 01–24 |
| 5 · 97–120 | 25 · 577–600 | 5 · 97–120 |
| 20 · 457–480 | 40 · 937–960 | 20 · 457–480 |

## Try a pack in slot 481

Close the game and move the unused `481` placeholder outside `Mods`. Rename a new compatible pack folder to `481` and put it in the same location. Its three body INIs should sit directly inside `481`. Reopen the menu and jump from page 1. The **top-left tile** on page 21 should now select your pack. Restart once to check that the selection persists.

See the [full guide](docs/GUIDE.md) for legacy packs, rebinding Ctrl+J, troubleshooting and restoring 480 slots.

## Optional local build

If you prefer to generate the upgrade from your own matching framework, follow the [Python builder instructions](docs/GUIDE.md#build-and-install). The builder checks your files before writing a separate output folder.

## Credits

**KuroKaze78** created Costume Customizer. **LoversLab** hosts the [original framework release](https://www.loverslab.com/files/file/7305-costume-customizer-framework-mod-v252-2282023/) and [community support thread](https://www.loverslab.com/topic/109195-costume-customization-mod/). The framework changelog credits **IceTree5** and **SavageMoonBoy** for earlier contributions. Thanks to **DarkStarSword**, the **3DMigoto contributors** and everyone who creates compatible packs.

**ding-is-ding** · Unofficial 960-slot expansion project. See [credits and attribution](CREDITS.md) for individual contributions and links.
