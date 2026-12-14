# Costume Customizer 960 for DOAXVV

**480 extra mod-pack slots · 40 pages · 24 slots per page**

This unofficial expansion doubles the capacity of [KuroKaze78’s Costume Customizer v2.5.2 on LoversLab](https://www.loverslab.com/files/file/7305-costume-customizer-framework-mod-v252-2282023/) for *Dead or Alive Xtreme Venus Vacation*. Your existing packs stay in folders `01`–`480`. The expansion adds empty slots `481`–`960` for packs you install yourself.

With the clothing menu open, press **Ctrl+J** to jump from the first page to slots **481–504**. Press it again to return. The jump keeps your current category.

> [!NOTE]
> **Preview build.** Offline checks passed for Common, Honoka and Marie across all 11 categories. In-game behaviour, performance and third-party mod managers still need testing.

[Installation and rollback](docs/GUIDE.md) · [Credits and sources](CREDITS.md) · [Release notes](CHANGELOG.md)

## Before you start

- Use a working **480-slot** installation of Costume Customizer v2.5.2 with 3DMigoto. Confirm that F3 opens the clothing menu with Takao or Dewa equipped.
- Check that folders `481`–`960` are unused. Keep any previous builds and backups outside `Mods`.
- For a local build, install [Python 3](https://www.python.org/downloads/windows/) with the Windows launcher. The script uses only the standard library.

The repository contains a builder and 20 new page labels. It reads the matching framework files on your computer and writes a separate patch folder. It never runs the game or the pack updater.

## Build and install

**Already have an `INSTALL` folder and `RESTORE-480.zip`?** Skip to step 3.

1. Close DOAXVV. Download the repository using **Code → Download ZIP** and extract it outside the game. Open a terminal in the folder containing `build.py`.
2. Run the command below with your actual CostumeCustomizer path. The target is the folder containing `Menu.ini`. Wait for **Build complete** and open `CC960-output`.

   ```powershell
   py -3 build.py "C:\Games\DOAX-VenusVacation\Mods\Costumes\CostumeCustomizer"
   ```

3. Close the game if it is running. Back up `Common.ini`, `Honoka.ini`, `Marie.ini`, `Menu.ini` and `update.bat` outside `Mods`. Keep the restore ZIP there too. Back up `d3dx_user.ini` from the game folder if present.
4. Copy **the contents of `INSTALL`** into `Mods\Costumes\CostumeCustomizer`. Merge `shared` and replace only the five files above. **Stop if Windows asks to replace a numbered pack file.** You can leave `update.bat` alone during installation.
5. Check that `CostumeCustomizer\481\Common.ini` exists. Launch the game, open **F3** on the first page and press **Ctrl+J**. Look for **481–504** at the bottom of the menu.

If the builder reports a mismatch, see the [compatibility checks](docs/GUIDE.md#compatibility-checks). It accepts the exact framework files used for this build. Other releases and customised INIs can differ even when they show the same version.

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

## Credits

**KuroKaze78** created Costume Customizer. **LoversLab** hosts the [original framework release](https://www.loverslab.com/files/file/7305-costume-customizer-framework-mod-v252-2282023/) and [community support thread](https://www.loverslab.com/topic/109195-costume-customization-mod/). The framework changelog credits **IceTree5** and **SavageMoonBoy** for earlier contributions. Thanks to **DarkStarSword**, the **3DMigoto contributors** and everyone who creates compatible packs.

**ding-is-ding** · Unofficial 960-slot expansion project. See [credits and attribution](CREDITS.md) for individual contributions and links.
