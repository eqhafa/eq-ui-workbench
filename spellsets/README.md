# EQ Spell Sets

Edit your EverQuest Legends spell sets outside the game: https://eqhafa.github.io/eq-ui-workbench/spellsets/

Open your `Name_server_LO#.ini` loadout files, edit the sets, and save. Saving downloads a zip with the
updated loadout file plus a `_backup_` copy of the original. Camp out before copying it back: the game
rewrites the file when you camp.

Optional, and remembered in your browser:
- **Spellbook export** – `/outputfile spellbook` in game writes `Name_server-CLASS-Spellbook.txt`;
  the spell list then defaults to spells you own.
- **Spell icons** – pick your `uifiles\default` folder to show the real gem icons.
- Your own `spells_us.txt` (through the Spellbook export button) replaces the bundled spell list.

## Updating the spell list after a patch

`spells.json` is built from the game's `spells_us.txt`:

    python3 spellsets/tools/build_spells.py "D:/EverQuest Legends/spells_us.txt"

It keeps the spells a casting class can memorise (no combat abilities such as Rogue poisons) with each
class's level and the icon number. Commit the new `spells.json` and the page picks it up.
