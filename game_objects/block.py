"""
# game_objects/block.py
# CMSC 495 - Capstone Project
# Block class for Breakout game
# Date: 05/17/2025
#
# Last Modified: 06/21/2025 by David Seiler
#
# This module defines the Block class, representing individual breakable
# bricks within the game. Includes optional support for durability and
# future power-up logic.
#
# Change Log:
# - 05/17/2025: Initial version created by David Seiler.
# - 05/20/2025: Refactored for pylint/PEP8 and finalized launcher structure.
# - 05/20/2025: fixed import paths and added docstrings.
# - 05/28/2025: Added damage and colorUpdate methods. reworked block_type to an int representing the health of that block_type -JP
# - 05/28/2025: Added support for dynamic block sizing via passed width/height,
#              updated surface rendering and rect logic to use dynamic dimensions. -DS
# - 06/20/2025: Integrated sprite list logic with damage-based frame switching. - DS
# - 06/21/2025: Implemented custom hitbox logic with adjustable padding constants. - DS
"""

import pygame
from core.settings import Settings

class Block(pygame.sprite.Sprite):
    """Represents a single block in the game."""

    # Optional padding to shrink rect for hitbox fine-tuning
    HITBOX_PAD_TOP = 17
    HITBOX_PAD_LEFT = 2
    HITBOX_PAD_RIGHT = 2
    HITBOX_PAD_BOTTOM = 1

    def update_image(self):
        """Update the block image based on current HP."""
        damage_level = self.max_hp - self.hp  # 0 = healthy, 1 = damaged, 2 = critical
        index = self.color_id * self.max_hp + damage_level
        original_image = self.sprite_list[index]
        scaled_image = pygame.transform.scale(original_image, (self.width, self.height))

        # Crop to visible (unpadded) area
        cropped_rect = pygame.Rect(
            self.HITBOX_PAD_LEFT,
            self.HITBOX_PAD_TOP,
            self.width - self.HITBOX_PAD_LEFT - self.HITBOX_PAD_RIGHT,
            self.height - self.HITBOX_PAD_TOP - self.HITBOX_PAD_BOTTOM
        )
        self.image = scaled_image.subsurface(cropped_rect).copy()

        # Update rect to match image and offset
        self.rect = self.image.get_rect(topleft=(
            self.position[0] + self.HITBOX_PAD_LEFT,
            self.position[1] + self.HITBOX_PAD_TOP
        ))

        # Optional: draw debug hitbox
        #pygame.draw.rect(self.image, (255, 0, 0), self.image.get_rect(), 1)

    def __init__(self, color_id, position, groups, sprite_list, width, height, max_hp=3):
        """
        Initialize a block.

        Args:
            block_type (str): Key representing block color/type.
            position (tuple): (x, y) top-left position.
            groups (list): Sprite groups to add the block to.
            surface_maker (SurfaceMaker): Utility for generating surfaces.
            width (int): Width of the block.
            height (int): Height of the block.
        """
        super().__init__(groups)
        self.color_id = int(color_id)
        self.sprite_list = sprite_list
        self.max_hp = max_hp
        self.hp = max_hp
        self.width = width
        self.height = height
        self.position = position
        self.update_image()

        #"""Initialize the block with a color and position."""
        #color = self.colorUpdate()
        #self.image = self.surface_maker.get_surf(
        #    color, (self.width, self.height), border_width=2)
        #self.rect = self.image.get_rect(topleft=position)
        
    #color update method
    #uses current block_type to pull color key from an ordered list -JP
    #def colorUpdate(self):
    #    """Update color based on current block_type value."""
    #    colorList = [
    #        "white", "green", "yellow", "orange", "red",
    #        "blue", "purple", "black"
    #    ]
    #    index = max(0, min(self.block_type, len(colorList) - 1))
    #    return Settings.BLOCK_COLORS.get(colorList[index], 'white')

    # Damage logic
    # Uses current block_type to either kill specific sprite or reduce its block_type and redefines image with new color - JP
    def damage(self):
        """Apply damage and update sprite; destroy if HP falls below 1."""
        self.hp -= 1
        if self.hp <= 0:
            self.kill()
        else:
            self.update_image()
            
    
        # Optional durability logic
        # self.health = int(block_type)  # if using health per block type

        # Optional upgrade logic
        # self.create_upgrade = create_upgrade

    # def get_damage(self, amount):
    #     self.health -= amount
    #     if self.health > 0:
    #         new_color = BLOCK_COLORS.get(str(self.health), 'gray')
    #         self.image = self.surface_maker.get_surf(
    #             new_color, (BLOCK_WIDTH, BLOCK_HEIGHT), border_width=2)
    #     else:
    #         # self.create_upgrade(self.rect.center)
    #         self.kill()
