## CHANGELOG ##

## 6/25/2025
- converted ball to use red sprite from paddles_and_balls.png
- added purple background tile from Backround_Tiles.png (last column)
- implemented tiled background rendering in draw_game()
- adjusted ball sprite scaling for visual consistency

_Contributors: David Seiler

## 6/23/2025
- added ball speed variable within ball.py
- added checks to update ball speed on brick hit
- added score combo system
- added score multiplier value hosted in ball.py

_Contributors: Joseph Patterson

## 06/17/2025 - Bugfix: HUD Background Obstruction Fix
## Modified:
- `core/game.py`

## Changes:
- Replaced `pygame.draw.rect()` call with a fully transparent surface to clear the HUD background behind the "LIVES:" label and hearts.
- This prevents the background rectangle from interfering visually with the ball during gameplay.

## Notes:
- Previously, the ball would appear behind a solid background rectangle covering the "LIVES:" UI, creating a jarring visual effect.
- This fix makes the background clearing invisible while maintaining consistent HUD rendering.

## Contributors:
- Ronald Fallarna

## 6/15/25
#updated docstrings 
- missing keybind loging doc strings for def's
- updated doc strings missing from game.py

# added sqlite3
- updated `highscore.py` to create a DB
- checks for DB and creates if one does not exist
- enables user to input initials
- stores initials and HS to DB
- displays top 10 high scores

# updates to HS screen
- updated HS screen to show highscores

# update to `keyboard_input.py`
- K_ESCAPE was not functioning as intended
- reformatted functionality so that hittings "esc" in settings - loads main menu
- restructured some code to have better edge case control / input collision or double tapping.

_Contributors: Trevor Rudd
## 6/14/2025

# Volume slider hold behavior and UI alignment
- Implemented continuous volume adjustment by holding left/right arrow keys using `volume_hold_key`, `volume_hold_timer`, and `update()` method in `settings.py`.
- Added `handle_keyup()` method in `settings.py` and routed it through `keyboard_input.py` to cancel hold behavior on key release.
- Adjusted volume slider bar position to dynamically align with resolution changes.
- Synced volume bar visual updates with sound_manager volume levels.
- Enhanced volume update precision and hold speed tweakability.
# modularity, bug fixes, and gameplay improvements
- Refactored `__init__()` and `update()` methods in `game.py` for modularity and readability. Broke out logic into helper methods.
- Fixed defect where blocks could take multiple hits from a single ball pass by refining collision detection logic.
- Added cooldown handling to ball collisions using `collision_cooldown` in `ball.py` to prevent multi-hit bugs.
- Ensured global ESC behavior properly resets the game and stops background music when exiting to the main menu.
- Updated Global ESC logic to avoid crashes when pressing ESC from the settings menu.

_Contributors: David Seiler

## 6/14/2025

#update to level change system
- added multiple levels (left with AI generated levels as place holders)
- added call to reset game to level 1 when trying again
- added call to reset game to level 1 when escaping from current game or return to menu.
- cleaned up un used calls due to level change refactor.

_Contributors: Trevor Rudd


## 6/2/2025

#updates to modularity
- moved game wide settings (stored in `keyboard.py`) into settings 
- effectivley made settings code more modular and followed pep-8 guidelines for specific def's handling functions.

_Contributors: Trevor Rudd

## 6/1/2025

# updated 
- updated resolution under `keyboard_input.py`
- changed resolution from SCALED to (( x,x )) to force resolutions / keep user from moving frame.
- NEXT CHANGE: to move resolution to a settings class

_Contributors: Trevor Rudd

## 05/29/2025 — UI Enhancement: Custom Font for Lives Indicator
## New Features:
- Integrated custom font file (04B_30__.ttf) for the "LIVES:" UI label.
- Replaced default SysFont with pygame.font.Font() using the new font located in assets/fonts/.

## Improvements:
- Enhanced visual consistency and style by matching the heart icons with a game-themed font.

## Notes:
- Font file used: 04B_30__.ttf
- Font attribution (if needed): Zelda-inspired font added for thematic consistency.

_Contributors: Ronald Fallarna_

## 05/27/2025 - Heart-Based Life System & UI Enhancements
## New Features
- Introduced visual life tracking using heart icons inspired by the Zelda UI style.
- Created HeartSprite class under utils/ to handle loading and displaying full/empty heart image
- Hearts dynamically update based on player lives via load_hearts() method.
- Replaced numeric life counter with labeled hearts ("LIVES: ❤️❤️♡") in top-left of the screen.

## UI Enhancements
- Added ui_font to differentiate smaller text from main title font.
- Positioned hearts relative to the width of the “LIVES:” label to ensure consistent spacing.
- Adjusted heart spacing and vertical alignment for better visual integration.
- Customized the font color of “LIVES:” label to golden yellow (RGB: 255, 215, 0) for better visibility.

## Refactoring 
- Removed numeric lives display from draw_game() and replaced with heart_sprites.draw(self.display).
- Ensured load_hearts() is called on game start and during resets to sync visuals with life count.
- Fine-tuned collision logic in ball.py to trigger heart updates and reset ball on life loss.

_Contributors: Ronald Fallarna_

# 05/26/2025

# added SoundManager class
- created sound_manager.py under utils/ for centralized sound handling
- automatically loads all .wav files from assets/sounds/ folder
- allows playback via filename keys without extensions

# added background functionality
- bgm_01.wav plays during gameplay
- music stops on pause or menu return
- music restarts when resuming play from pause

# added menu sound effects
- menu_open, menu_move, and menu_select play during menu navigation and selection

# added gameplay sound effects
- blip.wav plays on paddle and wall bounce
- hurt.wav plays when a life is lost
- lose.wav plays on game over
- brick_hit.wav plays when a brick is destroyed

# updated input handling for audio state changes
- pause and resume now properly stop and restart background music
- audio flows cleanly across game states without overlap

# added sound asset folder
- created assets/sounds/ to store background music and effect files

contributors: David Seiler

## 05/24/2025 Meeting notes

# sound assets and shit (work in assets folder)
- Dave

# Mouse controller / interacting with menu (mouse over) selection (work in mouse_input.py)
- Dylan

# resolution / (scene) scaling (settings.py)
- Dave

# Sprites for health (work in assets foler - point objects to correct class)

- Ronald (prefer Zelda template heart style)

# high score placeholder/brick break points counter (spitball ideas in group chat about brick points (highscore.py class under objects)

- Joseph


These tasks are due NLT Friday 0200 EST

## 05/24/2025 — Added input class refactord `game.py`

### added class and file structure (Input)

- now utilizing `input_handler.py` for user input
- added game reset function when user selects menu from pause

### add classes & Updated class descriptions and dates
- added mouse / controller class
- updated class information / dates / discriptions

### - add brick / physics
- added bricks to game
- updated settings and color for bricks using RGB codes

### Added surface maker class
- utilize surface maker through `block.py` and `level_builder.py` to generate blocks

### Added level builder class
-holds game levels 

### Future changes
- looking at creating more modular functionality for easier trouble shooting and dev.
- creating settings class so user can select screen size and possible mouse movement vs arrow keys.

### added asset folder
- use asset folder for art

_contributors: Trevor Rudd_

## 05/23/2025 — Menu functionality and esc crash 
## refactored settings file - re worked settings import using `Settings`
## reccomended changes

### Menu
- Added functioning menu.
  - High score
  - Game Modes
  - Exit

### Gameplay

- Added pause screen when pressing (esc)
- Pause screen allows to return to main menu/continue game

### Code clean up
- Removed place holder code and un needed elif statements
- added more structured for loop and if else statements for menu logic
- Refactored settings file - now resides in core. 
- Settings class now functions correctly.

### Added functionality

- added def `draw_pause`
- added def `draw_high_score`
- added def `draw_game_mode`
- updated def `draw`
- updated def `handle_events`
- updated def `__init__`

### reccomended changes
- Create def `user_life` or `user_hp`
  - beging breaking code down for modularity
  - smaller more concise functions
  - correct class and def names to snake_case (as we catch them)

### recc.. Changes continued.... Class creations
- `player_menu.py`
  - add `settings` to menu
  - `pause` def to menu
  - `game mode` to menu (use pointer to new game class ((IE: game2.py)))
- `Player_life.py`
- `Gameover.py`

### ADD __INIT__.py file
- In Python:

- A package is a directory that contains Python modules (.py files).

- Adding __init__.py allows you to import other modules from that folder using dot  notation (from game_objects import paddle).


_contributors: Trevor Rudd_



## 05/21/2025 — Game Over Screen & Life System Enhancements

## New Features
- Game Over State: Implemented a dedicated "gameover" state with a visual kill screen displaying “Game Over” and prompt to restart or quit.
- Replay Functionality: Players can now press ENTER from the Game Over screen to reset the game state and begin a new session without restarting the program.

## Bug Fixes
- Life Counter Functionality: Fixed an issue where the lives counter would not decrease when the ball was missed. Lives now decrement correctly, and the game ends at 0 lives.
- State Transition Fix: Corrected a TypeError when resetting the game by ensuring the lives variable remains a mutable list ([3]) instead of being overwritten by an int.


## Code Quality
- Added logic in handle_events() to support replaying after game over.
- Ensured reset_game() resets all necessary game objects and state variables to initial conditions.



_Contributors: Ronald Fallarna_

## 05/20/2025 — Gameplay Foundation & Refactoring

###  New Features
- Added `Paddle` and `Ball` classes under `game_objects/`, each as `pygame.sprite.Sprite`.
- Implemented paddle movement via arrow keys and A/D.
- Created collision logic for ball and paddle (with angled bounce).
- Ball resets to the paddle and becomes active on `SPACE` keypress.
- Ball resets to paddle when it misses (life tracking placeholder).

###  Dynamic Scaling
- Ensured paddle and ball adjust with window resizing.
- Addressed issues with ball behavior on resize (e.g., wall clipping, misalignment).

###  Code Cleanup & Standards
- Applied PEP8 and Pylint cleanup:
  - Added module/class/function docstrings.
  - Reordered imports where needed.
  - Removed unused imports (e.g., `walk`, `DEFAULT_WIDTH/HEIGHT` in `ball.py`).
- Some Pylint errors were **intentionally ignored**:
  - `no-member` for `pygame` methods due to type-checking limitations.
  - `unused-argument` for placeholder variables like `screen_height` (may be used later).
  - `missing-module-docstring` in modules now addressed via structured headers.

###  Refactored
- Cleaned up `game.py` to delegate all logic to `Paddle` and `Ball` objects.
- Simplified update loop to reflect active game state and input responsiveness.

###  Documentation
- Added structured file headers with author/date/changelog.
- Created consistent docstring style across all core classes.

---

## Next Up
- Implement block collision and removal
- Add life counter and game over condition
- Consider sprite support for visual upgrades

_Contributors: David Seiler_





 