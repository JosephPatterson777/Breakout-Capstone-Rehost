#Created by: Trevor Rudd
#Created on: 2025-05-24
#Last Modified: 2025-06-14 by David Seiler
#Description: This module handles keyboard input for the game.
# - 2025-06-14: Stop music when leaving play state via ESC - DS
# - 2025-05-28: Added dynamic resolution scaling logic, Escape key functionality,
#               and ensured consistent redraw behavior across modes. - DS
import pygame

class KeyboardInput:
    """Handles user keyboard input for the game."""

    def __init__(self, game):
        self.game = game

    def handle(self):
        """Handles all Pygame input events."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT: # pylint: disable=no-member
                self.game.running = False

            elif event.type == pygame.KEYDOWN: # pylint: disable=no-member
                self.handle_keydown(event)

            elif event.type == pygame.KEYUP: # pylint: disable=no-member / handles key release events -ds
                self.handle_keyup(event)


    def handle_keydown(self, event):
        """Handle key press based on game state. Utilizing settings.py"""
        key = event.key
        state = self.game.state

        if state == "settings":
            self.game.settings_handler.handle_keydown(event)

        elif state == "pause":
            self._handle_pause_input(key)

        elif state == "menu":
            self._handle_menu_input(key)

        elif state == "play":
            self._handle_play_input(key)

        elif state == "game_over":
            self._handle_game_over_input(key)

        elif state in ("high_score", "game_mode"):
            self.game.state = "menu"

        # Global ESC handling
        if key == pygame.K_ESCAPE:
            self._handle_global_escape(state)

    def handle_keyup(self, event):
        """Handle key releases, including volume slider stop"""
        if self.game.state == "settings":
            self.game.settings_handler.handle_keyup(event)

    def _handle_play_input(self, key):
        """Handle Play input"""
        if key == pygame.K_SPACE:
            self.game.ball.active = True

    def _handle_pause_input(self, key):
        """Handles pause logic input"""
        if key == pygame.K_RETURN:
            self.game.state = "play"
            pygame.mixer.music.load("assets/sounds/bgm_01.wav")
            pygame.mixer.music.play(-1)

    def _handle_game_over_input(self, key):
        """handles game over inpuit locig"""
        if key == pygame.K_RETURN:
            self.game.reset_game()
            self.game.state = "play"
            pygame.mixer.music.load("assets/sounds/bgm_01.wav")
            pygame.mixer.music.play(-1)
        elif key == pygame.K_ESCAPE:
            self.game.state = "menu"

    def _handle_global_escape(self, state):
        """Handles ESC key globally based on game state."""
        if state == "play":
            pygame.mixer.music.stop()
            self.game.state = "pause"
            self.game.sound_manager.play("menu_move")

        elif state == "pause":
            self.game.reset_game()
            self.game.state = "menu"
            self.game.sound_manager.play("menu_move")

        elif state in ["settings", "high_score", "game_mode", "game_over"]:
            self.game.state = "menu"
            self.game.sound_manager.play("menu_move")

        elif state == "menu":
            self.game.running = False

    def _handle_menu_input(self, key):
        """Navigate and select menu options."""
        if key == pygame.K_DOWN: # pylint: disable=no-member
            self.game.selected_option = (
                self.game.selected_option + 1) % len(self.game.menu_options)
            self.game.sound_manager.play("menu_move")  # play scroll sound
        elif key == pygame.K_UP: # pylint: disable=no-member
            self.game.selected_option = (
                self.game.selected_option - 1) % len(self.game.menu_options)
            self.game.sound_manager.play("menu_move")  # play scroll sound
        elif key == pygame.K_RETURN: # pylint: disable=no-member
            self.game.sound_manager.play("menu_select")  # Confirm selection sound
            selected = self.game.menu_options[self.game.selected_option]
            if selected == "Start":
                pygame.mixer.music.load("assets/sounds/bgm_01.wav")
                pygame.mixer.music.play(-1)  # Loop bgm_01 forever
                self.game.state = "play"
            elif selected == "Game Mode":
                self.game.state = "game_mode"
            elif selected == "High Score":
                self.game.state = "high_score"
            elif selected == "Settings":
                self.game.state = "settings"
            elif selected == "Exit":
                self.game.running = False