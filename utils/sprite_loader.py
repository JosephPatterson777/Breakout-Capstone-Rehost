# sprite_loader.py
# CMSC 495 - Capstone Project
# Sprite loading utility for Breakout game
# Date: 06/20/2025
#
# Last Modified: 06/21/2025 by David Seiler
#
# This module provides a utility function to load and slice a sprite sheet
# for breakout-style brick graphics. It returns a list of surfaces indexed
# by row-major order (color x damage level).
#
# Change Log:
# - 06/20/2025: Created load_sprite_sheet function to slice sheet into frames. - DS
# - 06/21/2025: Finalized structure and docstring formatting for clarity. - DS

import pygame

def load_sprite_sheet(path, frame_width=32, frame_height=16, rows=6, cols=3):
    """Loads breakout-style brick sprites from a sheet.

    Args:
        path (str): Path to the spritesheet image.
        frame_width (int): Width of each frame.
        frame_height (int): Height of each frame.
        rows (int): Number of brick color rows.
        cols (int): Number of damage states (columns).

    Returns:
        List[Surface]: A flat list of all brick surfaces (row-major order).
    """
    sheet = pygame.image.load(path).convert_alpha()
    bricks = []

    for row in range(rows):
        for col in range(cols):
            frame_rect = pygame.Rect(
                col * frame_width,
                row * frame_height,
                frame_width,
                frame_height
            )
            frame = sheet.subsurface(frame_rect)
            bricks.append(frame)
    return bricks