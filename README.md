# SaveFileManagerMod

A Hollow Knight: Silksong mod. Adds buttons to name and archive save files.

## Features

### Naming save files

- The mod adds a "Rename" button below each save file to give them a custom name, making it easier to keep track of your saves.
- Names are synchronized to your Steam Cloud.

### Archiving save files
- The mod adds an "Archive" button below each save file, allowing you to:
  - Move a save to the archive, freeing up one of your precious 4 slots.
  - Loading an archived save back into an empty slot.
  - Swapping an active save with one from the archive.
- Archived saves are still synchronized to your Steam Cloud.
- If you have [More Saves] installed, the archive will be the later pages of saves. In that case,
  this mod will simply allow you to move saves between pages.


## Dependencies

- [BepInEx]
- [I18N] (optional)
  - The mod will be displayed in english by default. If I18N is installed, additional languages will be available.
  - Note that currently, only english and german were checked by a human. The remaining languages are MTL/AI.


## Installation

### Managed installation

This mod should be compatible with the mod management tool of your choice. If any of them don't work, please open [an issue on GitHub](https://github.com/mich101mich/Silksong.SaveFileManagerMod/issues).

### Manual installation

Drop the downloaded and extracted files into your game folder's `Bepinex/plugins` folder.

In order for I18N translations to work, make sure that the `languages` folder is directly adjacent to the `SaveFileManagerMod.dll` file and that both
are within a subfolder (so for example `Bepinex/plugins/SaveFileManagerMod`) of plugins. Translations won't work if the files are directly inside
of the plugins folder.

## Guide

This mod adds two new buttons to each save slot:

![Silksong save slot with highlighting on the four buttons under the slot][intro 01 - buttons]

The buttons have the following functions (from left to right):

| Button | Function |
| ------ | -------- |
| Restore | Vanilla game button to restore an older save point. |
| Rename | Button added by this mod to give a custom name to the save file. |
| Archive | Button added by this mod to move the save file to the archive or swap it with an archived save. |
| Erase | Vanilla game button to erase the save data. |

![Buttons under the save slot with labels][intro 02 - button labels]

### Giving a custom name to a save file

| | |
| :-- | :-- |
| ![Second button under the save slot (rename) selected][rename 01 - button selected] | ![Text input dialog for renaming][rename 02 - dialog open] |
| 1. Select the rename button. <br><br> | 2. Click / confirm. The rename dialog appears. <br><br> |
| ![New name was typed into the text input dialog][rename 03 - name typed] | ![The save slot with the new name][rename 04 - done] |
| 3. Type the desired name. (**Keyboard required!**) <br><br> | 4. Press enter / return / confirm. <br> The new name will now appear on the save slot. <br> |

### Archiving a save file

1. Select / click the archive button.

   ![Third button under the save slot (archive) selected][archive 01 - button selected]

2. The archive dialog shows up.

   ![Archive dialog for selecting a save to swap with][archive 02 - dialog open]

3. Select an empty slot to archive to, or an existing slot to swap with.\
   Click / confirm to complete the action.


4. The save file is now archived.

   If you have `More Saves` installed, you can scroll to the slot that you archived to:
   ![Archived save slot][archive 05 - new location]

5. If you press the archive button from an empty slot, you can restore a save from the archive.

<!-- ==================== Links ==================== -->

[More Saves]: https://thunderstore.io/c/hollow-knight-silksong/p/Clazex/MoreSaves/
[BepInEx]: https://thunderstore.io/c/hollow-knight-silksong/p/silksong_modding/BepInExPack_Silksong/
[I18N]: https://thunderstore.io/c/hollow-knight-silksong/p/silksong_modding/I18N/

<!-- ==================== Images ==================== -->

[intro 01 - buttons]: https://github.com/mich101mich/Silksong.SaveFileManagerMod/blob/dev/assets/guide/intro%2001%20-%20buttons.png?raw=true
[intro 02 - button labels]: https://github.com/mich101mich/Silksong.SaveFileManagerMod/blob/dev/assets/guide/intro%2002%20-%20button%20labels.png?raw=true
[rename 01 - button selected]: https://github.com/mich101mich/Silksong.SaveFileManagerMod/blob/dev/assets/guide/rename%2001%20-%20button%20selected.png?raw=true
[rename 02 - dialog open]: https://github.com/mich101mich/Silksong.SaveFileManagerMod/blob/dev/assets/guide/rename%2002%20-%20dialog%20open.png?raw=true
[rename 03 - name typed]: https://github.com/mich101mich/Silksong.SaveFileManagerMod/blob/dev/assets/guide/rename%2003%20-%20name%20typed.png?raw=true
[rename 04 - done]: https://github.com/mich101mich/Silksong.SaveFileManagerMod/blob/dev/assets/guide/rename%2004%20-%20done.png?raw=true
[archive 01 - button selected]: https://github.com/mich101mich/Silksong.SaveFileManagerMod/blob/dev/assets/guide/archive%2001%20-%20button%20selected.png?raw=true
[archive 02 - dialog open]: https://github.com/mich101mich/Silksong.SaveFileManagerMod/blob/dev/assets/guide/archive%2002%20-%20dialog%20open.png?raw=true
[archive 05 - new location]: https://github.com/mich101mich/Silksong.SaveFileManagerMod/blob/dev/assets/guide/archive%2005%20-%20new%20location.png?raw=true
