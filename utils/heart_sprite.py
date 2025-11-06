"""
# utils/heart_sprite.py
# CMSC 495 - Capstone Project
# HeartSprite class for Breakout game
# Date: 05/27/2025

# Last Modified: 06/17/2020 by ROnald Fallarna
# Last Modified: 05/27/2025 by Ronald Fallarna

# Description: This module defines the HeartSprite class, a custom Pygame sprite used to visually represent the player's
# lives in the form of heart icons (full or empty). These icons are rendered in the top-left corner of the
# game screen during gameplay. The hearts are dynamically updated based on the player's current life count
# and are managed by the `heart_sprites` group in the main Game class.

Change Log:
- 05/27/2025: Initial version created and integrated with the heart-based life system.
- 06/17/2025 Added support for custom scaling of heart sprites by introducing optional `scale` parameter.
             Default heart icon size increased for better visibility on higher resolutions.
"""

import pygame

class HeartSprite(pygame.sprite.Sprite):
    """Sprite representing a heart icon (full or empty)."""

    def __init__(self, image_path, position, scale=1.5):  # Add a scale parameter
        super().__init__()
        original_image = pygame.image.load(image_path).convert_alpha()

        # Scale the image based on the given factor
        original_size = original_image.get_size()
        new_size = (int(original_size[0] * scale), int(original_size[1] * scale))
        self.image = pygame.transform.scale(original_image, new_size)

        self.rect = self.image.get_rect(topleft=position)