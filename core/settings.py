"""
# settings.py
# CMSC 495 - Capstone Project
# Game-wide Configuration Constants
# Date: 05/17/2025
#
# Last Modified: 06/21/2025 by David Seiler
#
# This module defines constants used across the Breakout game. Includes 
# window dimensions, layout ratios, block sizing, and placeholders for 
# future gameplay systems like power-ups and block types.
#
# Change Log:
# - 05/17/2025: Initial settings scaffolded.
# - 05/20/2025: Refactored for pylint/PEP8 and finalized launcher structure.
# - 05/24/2025: Added block colors - TR
# - 05/28/2025: Changed deafult launch resolution to 1280x720 - DS
# - 06/14/2025: Added volume slider hold behavior with repeat rate logic
#               and key release detection. Added dynamic volume updating. - DS
# - 06/14/2025: Implemented _handle_global_escape() to prevent ESC crash in settings
#               Prevented resolution change from forcing menu state in settings - DS
# - 06/21/2025: Adjusted GAP_SIZE and ROW_SPACING for better brick layout scaling. 
#               Deprecated use of BLOCK_COLORS due to sprite system. - DS
"""
import pygame



class Settings:

    """Game-wide configuration constants."""

    # Window settings
    DEFAULT_WIDTH = 1280
    DEFAULT_HEIGHT = 720
    FIXED_RESOLUTION = True
    FPS = 60

    # Layout/spacing
    GAP_SIZE = 3
    ROW_SPACING = int(2)
    TOP_MARGIN_RATIO = 1 / 30  # Scaled at runtime

    # Block size (placeholder values; adjust dynamically based on resolution)
    BLOCK_WIDTH = 100
    BLOCK_HEIGHT = 30

    # Placeholder for future block types (color or sprite based)
    BLOCK_COLORS = {
    "white": (255, 255, 255),
    "green": (0, 255, 0),
    "yellow": (255, 255, 0),
    "orange": (255, 165, 0),
    "red": (255, 0, 0),
    "blue": (0, 0, 255),
    "purple": (128, 0, 128),
    "black": (0, 0, 0),
    "gray": (120, 120, 120)  # optional: for special cases - potentially unbreakable -ds
}

    def __init__(self, game):
        self.game = game
        self.volume_hold_key = None
        self.volume_hold_timer = 0 #track held volume key -ds
        self.volume_hold_counter = 0 #initial delay before repeat -ds
        self.volume_hold_delay = 15 #counter for managing repeat rate -ds
        self.volume_hold_repeat_rate = 5 #speed of volume change while holding -ds

    def update(self):
        """Handle held volume key for continuous adjustment with delay and repeat rate."""
    # Volume hold behavior – DS
        if self.volume_hold_key:
            self.volume_hold_counter += 1

            if self.volume_hold_timer == 0:
                # Initial delay before repeat
                if self.volume_hold_counter >= self.volume_hold_delay:
                    self._adjust_volume()
                    self.volume_hold_timer += 1
                    self.volume_hold_counter = 0
            else:
                # After initial press, repeat at faster rate
                if self.volume_hold_counter >= self.volume_hold_repeat_rate:
                    self._adjust_volume()
                    self.volume_hold_counter = 0

    def _adjust_volume(self):
        if self.volume_hold_key == pygame.K_LEFT:
            self.game.sound_manager.set_volume(max(0.0, self.game.sound_manager.volume - 0.05))
        elif self.volume_hold_key == pygame.K_RIGHT:
            self.game.sound_manager.set_volume(min(1.0, self.game.sound_manager.volume + 0.05))
        self.game.sound_manager.play("menu_move")

    def handle_keydown(self, event):
        key = event.key
        state = self.game.state

        # Delegate to state-specific handler
        if state == "settings":
            self._handle_settings_input(key)
        elif state == "pause":
            self._handle_pause_input(key)
        elif state == "menu":
            self._handle_menu_input(key)
        elif state == "play":
            self._handle_play_input(key)
        elif state == "game_over":
            self._handle_game_over_input(key)
        elif state == "high_score" or state == "game_mode":
            self.game.state = "menu"

    def _handle_settings_input(self, key):
        selected = self.game.resolution_options[self.game.selected_setting]

        # Volume left/right hold logic – DS
        if selected == "Volume" and key in (pygame.K_LEFT, pygame.K_RIGHT):
            self.volume_hold_key = key
            self.volume_hold_timer = 0

            if key == pygame.K_LEFT:
                self.game.sound_manager.set_volume(max(0.0, self.game.sound_manager.volume - 0.05))
            elif key == pygame.K_RIGHT:
                self.game.sound_manager.set_volume(min(1.0, self.game.sound_manager.volume + 0.05))

            self.game.sound_manager.play("menu_move")
            return

        if key == pygame.K_DOWN:
            self.game.selected_setting = (self.game.selected_setting + 1) % len(self.game.resolution_options)
            self.game.sound_manager.play("menu_move")
        elif key == pygame.K_UP:
            self.game.selected_setting = (self.game.selected_setting - 1) % len(self.game.resolution_options)
            self.game.sound_manager.play("menu_move")
        elif key == pygame.K_RETURN:
            self._apply_selected_setting()
        elif key == pygame.K_ESCAPE:
            self.game.state = "menu"

    def _apply_selected_setting(self):
        selected = self.game.resolution_options[self.game.selected_setting]
        self.game.sound_manager.play("menu_select")

        if selected == "Fullscreen":
            self._toggle_fullscreen()
        elif selected == "1600x900":
            self._set_resolution((1600, 900))
        elif selected == "1280x720":
            self._set_resolution((1280, 720))
        elif selected == "Back":
            self.game.state = "menu"

    def _toggle_fullscreen(self):
        if self.game.fullscreen:
            self.game.display = pygame.display.set_mode(self.game.windowed_resolution)
            self.game.width, self.game.height = self.game.windowed_resolution
            self.game.fullscreen = False
        else:
            info = pygame.display.Info()
            native_res = (info.current_w, info.current_h)
            self.game.windowed_resolution = (self.game.width, self.game.height)
            self.game.display = pygame.display.set_mode(native_res, pygame.FULLSCREEN)
            self.game.width, self.game.height = native_res
            self.game.fullscreen = True

        self._update_after_resolution_change()

    def _set_resolution(self, resolution):
        self.game.display = pygame.display.set_mode(resolution)
        self.game.width, self.game.height = resolution
        self.game.fullscreen = False

        # Only reset game if not in settings menu
        if self.game.state != "settings":
            self.game.reset_game()
        self._update_after_resolution_change()

    def _update_after_resolution_change(self):
        self.game.update_font()
        for sprite in self.game.blocks:
            sprite.kill()
        self.game.blocks = self.game.level_builder.build_level(
            self.game.current_level, self.game.all_sprites, self.game.width, self.game.height
        )

    def handle_keyup(self, event):
        """Reset volume key hold when user releases left/right arrow"""
        if event.key in (pygame.K_LEFT, pygame.K_RIGHT):
            self.volume_hold_key = None
            self.volume_hold_timer = 0
            self.volume_hold_counter = 0

# Optional stretch: Power-up types
# POWER_UP_TYPES = ['speed', 'laser', 'heart', 'paddle_size']
