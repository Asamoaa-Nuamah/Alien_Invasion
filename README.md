# Alien Invasion

A 2D arcade shooter built with Python and Pygame. Pilot a ship along the bottom of a fullscreen window, stop the descending alien fleet, and survive as many levels as possible.

## Table of Contents

- [Features](#features)
- [How to Play](#how-to-play)
- [Gameplay and Scoring](#gameplay-and-scoring)
- [Requirements](#requirements)
- [Installation](#installation)
- [Running the Game](#running-the-game)
- [Controls](#controls)
- [Project Structure](#project-structure)
- [Configuration](#configuration)
- [Troubleshooting](#troubleshooting)
- [Development Notes](#development-notes)

## Features

- Fullscreen Pygame game window
- Keyboard controlled ship movement
- Three bullet firing limit
- Dynamically generated alien fleets
- Fleet edge detection and downward movement
- Multiple difficulty levels with increasing alien and bullet speeds
- Ship lives and game-over handling
- Live score, high score, level, and remaining ships display
- Clickable **Play** button and in-game reset
- BMP image assets for the ship and aliens

## How to Play

1. Launch the game with `python alien_invasion.py`.
2. Click the green **Play** button.
3. Move the ship horizontally with the arrow keys.
4. Press **Space** to fire bullets upward.
5. Destroy every alien in the fleet to advance to the next level.
6. Avoid alien collisions and prevent aliens from reaching the bottom of the screen.
7. The game ends when all three ships are lost. Click **Play** to start again.

## Gameplay and Scoring

- Each alien starts with a value of 50 points.
- Destroyed aliens add their point value to the score.
- Clearing a fleet creates a new fleet, advances the level, and increases the difficulty.
- Alien speed, ship speed, bullet speed, and alien point values increase at higher levels.
- The high score is retained while the game process remains running.
- The player begins with three ships.
- A ship is lost when an alien touches the ship or reaches the bottom of the screen.

## Requirements

- Python 3.8 or newer
- Pygame 2.6.1
- A graphical desktop environment capable of opening a fullscreen Pygame window

The Python dependency is recorded in [`requirements.txt`](requirements.txt):

```text
pygame==2.6.1
```

## Installation

Clone the repository, enter the project directory, and create a virtual environment.

### Linux and macOS

```bash
git clone https://github.com/Asamoaa-Nuamah/Alien_Invasion.git
cd Alien_Invasion
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### Windows

```powershell
git clone https://github.com/Asamoaa-Nuamah/Alien_Invasion.git
cd Alien_Invasion
py -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

> Linux users may need Pygame's system libraries (for example, SDL packages) if installation or game startup fails. Package names vary by distribution.

## Running the Game

With the virtual environment activated, run:

```bash
python alien_invasion.py
```

The game starts in a fullscreen window in an inactive state. Click **Play** to begin.

To leave the game at any time, press **Q**, close the window, or use your operating system's window controls.

## Controls

| Key or action | Result |
| --- | --- |
| Left Arrow | Move the ship left while held |
| Right Arrow | Move the ship right while held |
| Space | Fire a bullet |
| Q | Quit the game |
| Click **Play** | Start or restart the game |

Only three active bullets are allowed on screen at one time.

## Project Structure

```text
.
├── alien_invasion.py  # Main game loop and game orchestration
├── settings.py        # Static and per-level game settings
├── game_stats.py      # Score, level, ships, and active-state tracking
├── scoreboard.py      # Score, high-score, level, and ship rendering
├── ship.py            # Player ship behavior and image
├── bullet.py          # Bullet creation and movement
├── alien.py           # Alien behavior and image
├── button.py          # Play button rendering and handling
├── requirements.txt   # Pygame dependency
├── images/
│   ├── ship.bmp
│   └── alien.bmp
└── .gitignore
```

### Main classes

- `AlienInvasion` initializes Pygame and coordinates events, updates, collisions, fleets, and rendering.
- `Settings` stores screen dimensions, movement speeds, bullet limits, fleet behavior, and level multipliers.
- `GameStats` records the remaining ships, current score, level, high score, and active state.
- `Scoreboard` prepares and draws all scoreboard text and ship icons.
- `Ship` loads and moves the player's ship.
- `Bullet` creates and moves upward-traveling projectiles.
- `Alien` loads and updates an individual alien.
- `Button` renders the Play button.

## Configuration

Core settings can be adjusted in [`settings.py`](settings.py).

| Setting | Default | Purpose |
| --- | ---: | --- |
| `screen_width` | 1200 | Initial width before fullscreen resolution is detected |
| `screen_height` | 800 | Initial height before fullscreen resolution is detected |
| `bg_color` | `(230, 230, 230)` | Light gray background |
| `ship_speed` | 1.5 | Ship movement speed |
| `ship_limit` | 3 | Starting number of ships |
| `bullet_speed` | 3.0 | Bullet movement speed |
| `bullets_allowed` | 3 | Maximum active bullets |
| `alien_speed` | 1.0 | Alien horizontal speed |
| `fleet_drop_speed` | 10 | Distance a fleet drops at an edge |
| `speedup_scale` | 1.1 | Speed multiplier after each level |
| `score_scale` | 1.5 | Alien point-value multiplier after each level |

The game currently uses `pygame.FULLSCREEN`, so the actual window dimensions are taken from the monitor. Images are loaded relative to the project working directory, so run the game from the repository root.

## Troubleshooting

### `ModuleNotFoundError: No module named 'pygame'`

Activate the virtual environment and install dependencies:

```bash
python -m pip install -r requirements.txt
```

### The game window does not appear

Make sure Pygame is installed in the Python environment used to run the script:

```bash
python -m pip show pygame
python alien_invasion.py
```

On a remote server or headless system, Pygame requires a display. Run it on a desktop session.

### The ship or alien is missing

Confirm that the following files exist:

```text
images/ship.bmp
images/alien.bmp
```

Run the game from the repository root so these relative image paths resolve correctly.

### The screen is too large or too small

The game is fullscreen and uses the current monitor resolution. Alien and UI placement scale around the detected screen size, but the image sizes are fixed to a scaled pixel width set in `ship.py` and `alien.py`.

## Development Notes

- Pygame sprite groups are used for bullets and aliens.
- Collision detection uses `pygame.sprite.groupcollide` for bullet-alien hits and `pygame.sprite.spritecollideany` for ship-alien hits.
- No test suite or build step is currently included.
- The high score is session-only and resets when the application closes.
- The game loop is started by the `if __name__ == '__main__':` block in [`alien_invasion.py`](alien_invasion.py).
