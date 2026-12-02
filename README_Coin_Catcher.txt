# Coin Catcher — Pygame Prototype

## Requirements
- Python 3.10 or newer
- pygame (or pygame-ce)

## Install
```bash
py -m pip install pygame
```
If you use pygame-ce, install it with:
```bash
py -m pip install pygame-ce
```

## Run
Open PowerShell in the folder containing `coin_catcher.py` and run:
```bash
py coin_catcher.py
```

## Controls
- LEFT / RIGHT arrows or A / D: move basket
- SPACE: start
- R: restart after game over
- ESC: quit

## Game rules
- Catch each gold coin: +10 points
- Hit a red bomb: lose one life
- Start with 3 lives
- Survive for 60 seconds to finish the round
