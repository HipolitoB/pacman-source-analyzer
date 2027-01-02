# pacman-source-analyzer

[![CI](https://github.com/HipolitoB/pacman-source-analyzer/actions/workflows/ci.yml/badge.svg)](https://github.com/HipolitoB/pacman-source-analyzer/actions/workflows/ci.yml)

## About

**Live Demo:** [https://hipolitob.github.io/pacman-source-analyzer/](https://hipolitob.github.io/pacman-source-analyzer/)

`pacman-source-analyzer` models classic arcade ghost targeting personalities (*Chase*, *Scatter*, *Frightened*) and tile-grid state transitions in Python.


## Preview

![Pac-Man Ghost AI Analyzer Live Demo](assets/demo-preview.png)

## Features

- **Ghost AI State Machine:** Simulates target-tile calculation for `Blinky`, `Pinky`, `Inky`, and `Clyde` across `CHASE`, `SCATTER`, and `FRIGHTENED` modes.
- **Interactive 28x36 Web Visualizer:** HTML5 `<canvas>` grid in `web/index.html` with click-to-move Pac-Man, Blinky/Clyde coordinates, Clyde's 8-tile scatter radius, and dashed targeting lines.
- **Unit-Tested Behavior:** Verifies mode switching and tile targeting in `tests/`.

## How to Use

### Run CLI

```bash
python -m analyzer --mode CHASE --px 14 --py 23 --dir UP
```

### Run Tests

```bash
python -m unittest discover -s tests -v
```
