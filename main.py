"""
main.py
CMSC 495 - Capstone Project
Breakout Game Launcher
Date: 05/17/2025

Last Modified: 05/20/2025 by David Seiler

This script serves as the main entry point for launching the Breakout game.
It initializes the Game object and starts the main loop. Upon exit, it calls
pygame.quit() to ensure a clean and proper shutdown of all resources.

Change Log:
- 05/17/2025: Initial version created.
- 05/20/2025: Refactored for pylint/PEP8 and finalized launcher structure.
"""

from core.game import Game

if __name__ == '__main__':
    game = Game()
    game.run()
    import pygame
    pygame.quit() # pylint: disable=no-member
