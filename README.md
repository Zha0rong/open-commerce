# Open Commerce

A Crusader Kings III mod for **1.21.2 Florin**. Feudal rulers can run profit routes alongside distribution routes. All government types gain trade post permission, and landed rulers can undertake Great Plaza projects where local and DLC requirements allow.

## Trade limits in v0.6.0

| Setting | Base value |
| --- | ---: |
| Profit routes | 10 |
| Route length in province hops | 50 |
| Markets per profit route | 10 |
| Goods types per profit route | 5 |
| Trade capacity | 150 |
| Distribution routes for dukes, kings, emperors and hegemons | 10, 11, 12, 13 |

These fixed settings apply to players and AI. Vanilla AI planning limits still restrict how far the AI searches. Existing bonuses can change your actual limits. Purchase and sale price modifiers, residences and succession are unchanged. There is no preset menu.

## Build and install on Windows

Use Python 3.9 or newer and a local Steam installation of CK3 1.21.2. No Python packages are required. Enable the DLC that provides trade and the Great Plaza. The build reads the game files without modifying them.

1. Download the repository using **Code → Download ZIP** and extract it.
2. Open PowerShell in the extracted folder. Adjust the game path if Steam uses another library.

```powershell
python build.py "C:\Program Files (x86)\Steam\steamapps\common\Crusader Kings III\game"
```

3. Extract the generated **Open-Commerce-v0.6.zip** into your Documents folder under `Paradox Interactive\Crusader Kings III\mod`. The folder should contain `open_commerce.mod` and `open_commerce\descriptor.mod`. Move any older Open Commerce installation out first to avoid leftover preset files.
4. Restart the launcher, add **Open Commerce** to a clean playset and start a new game.

## Compatibility and testing

The build generates overrides for governments, title types, great districts and republic projects. Mods editing those definitions or the same trade limits can conflict. Test with a feudal king, check the profit and distribution planners, then try a trade post and the Great Plaza in an eligible capital. Report the CK3 version, DLC, ruler, playset and reproduction steps with any issue.

The repository contains the mod authoring files. Generated packages include locally derived game scripts and are excluded from Git. This is an unofficial fan project.
