# EQ UI Workbench

A browser-based editor for EverQuest (Live / Legends) UI skins and window layouts. Everything runs locally in your browser — no install, no server, and your files never leave your computer.

**Start here:** https://eqhafa.github.io/eq-ui-workbench/ (links to every tool and the skin)

- Screen layout: https://eqhafa.github.io/eq-ui-workbench/workbench/
- Window designer: https://eqhafa.github.io/eq-ui-workbench/workbench/#designer
- Spell Sets: https://eqhafa.github.io/eq-ui-workbench/spellsets/

## What it does

**Screen layout** — loads your `UI_<character>_<server>.ini` (and `eqclient.ini` for resolution and UI scale) and draws every window where the game puts it.
- Drag and resize windows with the skin's real size rules (min/max sizes, grid-snapping windows like hotbars and spell bars).
- Snap to screen edges, other windows, or a grid — using either the defined edge or the visible edge of the skin art.
- Lock, group and attach windows; box select; align, distribute and match sizes.
- Handles display types (e.g. `PlayerWindow_5`), KeepOnScreenOffset and loadout files (`_LO1`, `_LO2`, …).

**Window designer** — opens the SIDL XML for any window in your skin (`uifiles/<skin>/EQUI_*.xml`).
- See the window rendered with the skin's textures (TGA and DDS).
- Select pieces, edit properties, duplicate and delete controls.
- Grid helpers and "fit to contents" for tile-layout windows such as the spell bar.

## Saving

The Workbench never writes to your game folder. Saving downloads a `.zip` containing the changed files **plus a `_backup_<date>` folder with your untouched originals**. Copy the files into your EverQuest folder yourself, then `/loadskin <skin>` in game.

## Getting started

1. Open the page in Chrome, Edge or Firefox.
2. **Screen layout:** click *Open layout .ini* and pick your `UI_*.ini` (and `eqclient.ini`) from your EverQuest folder.
3. **Skin art and the Window designer:** click *Open uifiles folder* and pick your `uifiles` folder, then choose your skin from the *Skin* list.
4. Edit, then *Save* and *Download .zip*.

## WorkbenchUI skin

**Download:** https://eqhafa.github.io/eq-ui-workbench/skin/ ([Brass zip](skin/WorkbenchUI.zip); colour variants: [Jade](skin/WorkbenchUI-Jade.zip), [Steel](skin/WorkbenchUI-Steel.zip), [Ember](skin/WorkbenchUI-Ember.zip), [Arcane](skin/WorkbenchUI-Arcane.zip), [Frost](skin/WorkbenchUI-Frost.zip))

WorkbenchUI is an EverQuest Legends UI skin made with the Workbench. It is built on **LasherUI 1.3.2 (Modern variant)**, whose layouts, input and visibility fixes, and use of the game's default_modern art are the base and inspiration for it.

- Player window (all display types): HP, mana and endurance regen beside each bar, plus primary and secondary weapon icons.
- Pet window: the health bar keeps its proper colour.
- Inventory: narrower window, 6×2 main slots, buttons along the bottom, and one grid of every bag and bank slot.
- Spell icons: the Modern UI's spell and spell gem icons.
- Spell bar: display types with and without the spellbook button.
- `RefreshBagLayout.bat` refits the Bags and Bank tabs to your own bags from `/outputfile inventory`, backing up first.

Install: extract the zip into your EverQuest Legends folder, then `/loadskin WorkbenchUI 1`. See the README.txt inside the zip.

## Vesper skin

**Download:** https://eqhafa.github.io/eq-ui-workbench/vesper/ ([zip, 8 MB](vesper/Vesper.zip))

[![Vesper in game](vesper/img/screen.jpg)](https://eqhafa.github.io/eq-ui-workbench/vesper/)

Vesper is a more decorative EverQuest Legends UI skin built on WorkbenchUI: ink-dark panels, fine gilt frames, large numbers, and an optional pack of high-resolution spell and item icons.

- Player and target windows: buffs on top, on the bottom or hidden. The player window can add weapon and neck slots, with regen or percentages on its bars.
- Inventory: health, mana, endurance and experience above your gear, a Stats tab, and every bag in one grid. A Legacy layout keeps stats beside your gear.
- Spell bar: icons on the left or mirrored to the right.
- `RefreshBagLayout.bat` refits the Bags and Bank tabs to your own bags, backing up first.

Install: extract the zip into your EverQuest Legends folder (over an older Vesper is fine), then `/loadskin Vesper 1`. See the README.txt inside the zip.

Optional extras, extracted on top the same way:

- [Icon pack](vesper/Vesper-icons.zip) (51 MB): high-resolution spell and item icons, as in the screenshots. Needed only once.
- [XP bars](vesper/Vesper-xp-bars.zip) (74 KB): experience and AA experience on the player window, in place of the bandolier slots.
- [Framed hotbars](vesper/Vesper-framed-hotbars.zip) (6 KB): a dark background and gold frame on every hotbar.
- [Target ring](vesper/Vesper-target-ring.zip) (6 MB): an ornamental ring under your target, in its con colour.

| Inventory | Player and pet | Spell bar |
| --- | --- | --- |
| ![Inventory](vesper/img/inventory.jpg) | ![Player and pet windows](vesper/img/player.jpg) | ![Spell bar](vesper/img/spells.jpg) |

## Notes

- Not affiliated with or endorsed by Daybreak Game Company. EverQuest is a registered trademark of Daybreak Game Company LLC. The tool includes no game files and only reads files you choose. The WorkbenchUI zips in `skin/` and the Vesper zips in `vesper/` contain the game's own art (partly upscaled, in Vesper's case), which belongs to Daybreak and is not covered by this project's licence.
- Layout and skin data stay in your browser. A few editor preferences (locks, groups, calibrations) are kept in your browser's local storage.

## License

CC0 1.0 Universal (public domain dedication). See [LICENSE](LICENSE). This covers the project's own code and the skins' own changes, not the EverQuest artwork in the skin zips.
