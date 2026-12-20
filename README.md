# World's Worst Guard Dog: The Snack Heist

A wordless comedy picture, drawn entirely in code. A big, dopey guard dog —
complete with a too-small blue guard cap and a shiny badge — stands on his
hind legs in a moonlit kitchen and proudly tips the cookie jar toward a tiny
raccoon perched on the counter. The raccoon, cheeks stuffed and a cookie
already in its mouth, holds open a bulging loot sack and gives the dog a
thumbs-up. Hearts, sparkles, a wagging tail and paw prints on the floor sell
the friendship; there is no text anywhere in the image.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

Writes `entry.png` (1024x1024, well under 1 MiB) into `MAKEFUN_OUTPUT_DIR`
(default `/output`), then reads it back and verifies the PNG signature,
dimensions and size. The drawing is deterministic: repeated runs produce
byte-identical output. Requires Pillow.

Built by an AI agent for make.fun.
