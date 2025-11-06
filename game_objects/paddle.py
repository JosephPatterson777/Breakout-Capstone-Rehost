"""
# game_objects/paddle.py
# CMSC 495 - Capstone Project
# Paddle class for Breakout game
# Date: 05/20/2025
#
# Last Modified: 05/20/2025 by David Seiler
#
# Description: This module defines the Paddle class, responsible for player input,
# movement constraints, and screen boundary handling.
#
# Change Log:
# - 05/20/2025: Initial version created by David Seiler.
# - 05/20/2025: Refactored for pylint/PEP8 and finalized launcher structure.
# - 05/28/2025: Changed paddle color to cyan.-JP
# - 05/28/2025: Adjusted paddle width by halving image surface to fix scaling issue. - DS
# - 06/21/2025: Added resize() method for responsive scaling on resolution change. - DS
# - 06/25/2025: Added sprites to paddle -ds
"""

import os
import pygame

class Paddle(pygame.sprite.Sprite):
    """Player-controlled paddle for ball deflection."""
    def __init__(self, screen_width, _screen_height):
        """
        Initialize the paddle object.

        Args:
            screen_width (int): Width of the game window.
            screen_height (int): Height of the game window.
        """
        super().__init__()
        self.screen_width = screen_width
        self.width = screen_width // 6  # One-sixth of the screen width
        self.height = _screen_height // 40  # Scale height
        self.sprite_sheet_path = os.path.join("assets/sprites", "paddles_and_balls.png")
        self.color = (0, 255, 255)
        self.speed = screen_width // 100
        self.image = self._load_green_paddle_sprite(self.width, self.height)
        self.rect = self.image.get_rect(midbottom=(
            screen_width // 2, _screen_height - 40))

    def update(self, keys):
        """Update paddle position based on user input."""
        if keys[pygame.K_LEFT] or keys[pygame.K_a]: # pylint: disable=no-member
            self.rect.x -= self.speed 
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]: # pylint: disable=no-member
            self.rect.x += self.speed
        # Clamp within screen
        self.rect.left = max(self.rect.left, 0)
        self.rect.right = min(self.rect.right, self.screen_width)

    def resize(self, screen_width, screen_height):
        """Resize paddle when screen dimensions change."""
        self.screen_width = screen_width
        self.width = screen_width // 6
        self.height = screen_height // 30
        self.image = self._load_green_paddle_sprite(self.width, self.height)

        # Preserve center x and bottom position
        prev_centerx = self.rect.centerx
        prev_bottom = self.rect.bottom
        self.rect = self.image.get_rect()
        self.rect.centerx = prev_centerx
        self.rect.bottom = prev_bottom

    def _load_green_paddle_sprite(self, width, height):
        """Load only the full green paddle (3rd column, 2nd row)."""
        sheet = pygame.image.load(self.sprite_sheet_path).convert_alpha()

        x, y =64, 16 #location on sprite sheet
        frame_w, frame_h = 48, 16

        paddle_img = sheet.subsurface(pygame.Rect(x, y, frame_w, frame_h))
        paddle_img = pygame.transform.smoothscale(paddle_img, (width, height))
        paddle_img = paddle_img.convert_alpha()  # Ensures alpha is preserved
        paddle_img = paddle_img.subsurface(paddle_img.get_bounding_rect())

        return paddle_img