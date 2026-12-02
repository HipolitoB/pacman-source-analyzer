# pacman-source-analyzer

Clean-room reproduction and tile-target analyzer for classic Namco arcade **Pac-Man Ghost AI** (Blinky, Pinky + original `UP` overflow bug, Inky vector doubling, and Clyde 8-tile scatter fallback), paired with an interactive browser tile calculator (`web/index.html`).

## Run & Test
```bash
python -m analyzer.ghost_ai
python -m unittest discover -s tests -v
```
