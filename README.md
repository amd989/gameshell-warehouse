# GameShell Warehouse

Games for the ClockworkPi GameShell, made for [GameShell OS](https://github.com/amd989/GameShell-OS).

## Get the games

On the GameShell, with Wi-Fi on: Warehouse, "Add new warehouse...", then enter

```
github.com/amd989/gameshell-warehouse
```

Open it, choose a game and press A to download it. Press A again to play. Y shows a picture, X removes the game.

## Add a game

1. Make a folder `games/<name>` with a `game.json`:

   ```json
   {
     "title": "My Game",
     "type": "launcher",
     "file": "https://github.com/amd989/gameshell-warehouse/releases/download/my-game/my-game.tar.gz",
     "shots": "preview.png",
     "author": "Your name",
     "license": "MIT"
   }
   ```

   `file` and `shots` are full addresses, or names of files in the same folder. Large files belong in a release. `shots`
   may be left out; it is shown at its own size, so 320x195 or smaller fits.
2. Run `python tools/index.py` and commit the new `index.json` with it.

| Type | File |
| --- | --- |
| `launcher` | `.tar.gz` with one folder, named exactly like the title. In it a `.love` file, or a `<title>.sh` that starts the game |
| `pico8` | `.p8.png` or `.p8`. Players need their own PICO-8 |
| `tic80` | `.tic` |

Compiled programs have to be built for armhf (32-bit ARM); GameShell OS is Debian 13.

**Updates.** Keep the address of `file` the same and replace the file behind it. GameShell OS notices that and shows "New". With a new
address the game would not be recognised as an update.

Only add games, pictures and music that may be shared. Each game keeps its own license, named in its `game.json`.
The branch has to be called `master`: the GameShell looks for the list there.
