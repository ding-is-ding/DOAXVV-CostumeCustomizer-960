# Installation, testing and rollback

[Back to the README](../README.md) · [Credits](../CREDITS.md)

## Compatibility checks

Use the 20-page, 480-slot version of [Costume Customizer v2.5.2](https://www.loverslab.com/files/file/7305-costume-customizer-framework-mod-v252-2282023/). Test your existing F3 menu before changing anything. The standard folder ends in `Mods\Costumes\CostumeCustomizer`. Keep that name and location because the framework uses those paths internally.

The builder compares SHA-256 hashes in [checksums.txt](../checksums.txt) against five framework files and three files in `DISABLED template`. It also verifies the new labels and the five patched files. The inputs must match byte for byte, including line endings. You do not need to move or share your original 480 packs.

| Message or symptom | What to check |
| --- | --- |
| Windows cannot find `py` | Try `python --version`. If it shows Python 3, use `python build.py` with the same quoted folder path. |
| Missing file | Point the builder at the folder that contains `Menu.ini`, `update.bat` and `DISABLED template`. Extract archives before building. |
| Input mismatch | Identify the listed file. A hotkey edit, compatibility patch or alternate release can change it. Keep custom fixes and compare against a clean copy before deciding whether to merge changes. |
| Output or label mismatch | Discard the incomplete output after checking it contains no personal files. Extract a fresh copy of the repository and retry. |
| Slot already exists | Inspect it. If the expansion is already installed, skip installation. Never overwrite a pack to make this check pass. |
| Output folder already exists | Move the old output outside the project, including its restore ZIP, before building again. |

## Install the generated files

1. Follow the [build instructions](../README.md#build-and-install). The script creates `CC960-output` beside `build.py`. It makes no changes to the source installation.
2. Close DOAXVV and keep backups outside `Mods`. Back up the five files below and the game’s `d3dx_user.ini` if present. Keep `RESTORE-480.zip` with the backups.
3. Copy everything **inside** `INSTALL` into the existing CostumeCustomizer folder. Merge the shared directory. If Windows asks to replace a file inside any numbered folder, cancel the copy and inspect that folder.
4. Verify that `481\Common.ini` and `960\Marie.ini` sit directly under the existing CostumeCustomizer directory. An extra `INSTALL` or `CostumeCustomizer` layer will break the paths.

| Files | Change |
| --- | --- |
| `Common.ini`, `Honoka.ini`, `Marie.ini` | Extend page limits, cursor selection, icon and preview references, and the lookup used to restore saved pack numbers |
| `Menu.ini` | Append the Ctrl+J binding and its command list |
| `update.bat` | Change the upper bound of the folder creation loop from 480 to 960 |
| `shared/LeftMenu_Page20.png` through `LeftMenu_Page39.png` | Display the new ranges. Internal page numbers start at zero. |
| `481` through `960` | Add 480 placeholder folders with three template INIs apiece |

The new folders already contain their placeholders. **Skip `update.bat` for this installation.** The original updater executable is unchanged. Running the batch file can regenerate INIs in existing packs. Back up custom pack INIs before using it for a legacy pack that requires regeneration. Compatibility with the updater and third-party managers above slot 480 is unverified.

## First in-game test

- [ ] Equip Takao or Dewa, press F3 and confirm an existing pack still works.
- [ ] On page 1, press Ctrl+J. The label should change to 481–504. Press Ctrl+J again to return.
- [ ] Close the game. Move the unused `481` placeholder outside `Mods`. Put one new compatible pack in its place. Check for `481\Common.ini`, `481\Honoka.ini` and `481\Marie.ini` alongside the pack’s assets.
- [ ] Open page 21, hover over the top-left tile and choose a supported option. Restart the game to check that the selection persists.
- [ ] For an end-of-range check, use slot 960 at the bottom right of page 40. Advance once in the same category to return to page 1.

Try a few packs before filling the new pages. Loading time and memory use may change as packs are added. Keep separate backups of any new packs, as the restore ZIP contains only the five original framework files.

## Change the shortcut

Open the installed `Menu.ini`, search for `[KeyCC960Jump]` and change only the line `Key = Control J`. For example, use `Key = Control K` if that key is free in your setup. Save and restart the game. The key is active only in the F3 clothing menu. The material editor has its own controls.

## Troubleshooting

| Symptom | What to try |
| --- | --- |
| Ctrl+J does nothing | Open the F3 clothing menu first. Search the installed `Menu.ini` for `[KeyCC960Jump]` and check for conflicting keybinds. |
| Page 21 sends you back to page 1 | Check all three body INIs for `global $maxPages = 40`. Restore a consistent set of patch files if an update replaced one. |
| Page range is missing | Check for the new PNGs inside the existing `shared` folder. Page 21 uses `LeftMenu_Page20.png`. |
| A new tile shows no outfit | Placeholders contain no costumes. Check the folder depth, pack compatibility, body type and selected category. |
| A manager stops at 480 | Install higher packs manually. The patch does not change external managers. |
| A mod reload reports an error | Record the first error, affected file, slot and body type. Restore the original setup if necessary. |

## Roll back to 480 slots

1. While the expansion is active, switch any selections above 480 back to original packs. Close the game.
2. Move folders `481`–`960` outside `Mods`, keeping the packs you added.
3. Restore the five original framework files from your own backup or extract the contents of the matching `RESTORE-480.zip` into CostumeCustomizer. Choose the backup that matches your previous installation.
4. The extra 20 page labels can remain in `shared`. The original INIs ignore them. Restore `d3dx_user.ini` only if needed, since doing so also rolls back other saved mod settings.
5. Launch the game and confirm that an original pack loads and the menu wraps after page 20.
