# FireRed with cheats, in the browser

`index.html` adds a set of cheats to your own FireRed file and runs the game in the browser.

**No game is included.** You need an original FireRed USA 1.0 `.gba` file
(SHA-1 `41cb23d8dccc8ebd7c649cd8fbb58eeace6e2fdc`). It stays on your device. Please don't commit it here.

## Play

1. Download `index.html` and double-click it, or open the hosted page if GitHub Pages is on.
2. Choose your FireRed file and press Play.

To host it, go to Settings > Pages, pick "Deploy from a branch", then this branch and `/ (root)`.

Saves are kept in the browser that you play in. The downloaded page and the hosted page keep separate
saves. To move one, use "Export Save File" and "Import Save File" in the game bar.

## Change it

`index.html` is generated, so edit these and run `python3 build.py` (no dependencies):

- `src/page.html`: the page itself
- `patch/firered-cheats.ups`: the cheats, as a UPS patch
- `vendor/emulatorjs/`: unmodified files from the npm packages `@emulatorjs/emulatorjs` 4.2.3 and
  `@emulatorjs/core-mgba` 4.2.3

## Licences

EmulatorJS is GPL-3.0 (`vendor/emulatorjs/LICENSE`, [source](https://github.com/EmulatorJS/EmulatorJS)).
The core is mGBA, MPL-2.0 ([source](https://github.com/EmulatorJS/mgba)), built with RetroArch, GPL-3.0
([source](https://github.com/EmulatorJS/RetroArch)). Not affiliated with Nintendo.
