"""
# core/game.py
# CMSC 495 - Capstone Project
# Main game controller for Breakout
# Date: 05/17/2025
#
# Last Modified: 06/21/2025 by David Seiler

#
# Description:
# This script defines the main Game class responsible for initializing the game window,
# managing game states (menu vs. gameplay), handling input events, updating game logic,
# and rendering all visual elements. It includes a dynamic layout system to support
# real-time window resizing and scalable object placement.
#
# Change Log:
# - 06/25/2025: Added backgrounds to levels -ds
# - 06/24/2025: Implemented Collision cooldown and score multiplier based on hit combo
# - 06/17/2025: Bug Fix: Lives Display Background Obstruction
#               Removed the solid rectangular surface background behind the **"LIVES:"** label and heart icons.
#               Fixed visual issue where the ball appeared to pass behind a dark rectangle due to unnecessary
#                    `pygame.draw.rect()` call.
#               Now, only the font text and heart images render, preserving full gameplay visibility.
#               This fix ensures a cleaner UI by removing visual obstructions and preventing gameplay elements
#                     from appearing "under" the HUD.
#               Tested to confirm the ball now passes freely without interference from the UI layer.
# - 06/14/2025: Linked settings_handler update() and keyup() for volume slider hold – DS
# - 06/14/2025: Modularized update() and __init__() for readability; reworked block collision to damage 
#               one block per frame with improved bounce handling. - DS
# - 06/01/2025: Reintegrated Ronald's heart-based life system with layout/spacing fixes.
#               Replaced placeholder life counter with full/empty heart sprites. -DS
#               Adjusted alignment for "LIVES:" label and heart icons. - DS
# - 05/30/2025: Added high score saving and display screen to game over flow. - JP
# - 05/29/2025: Integrated custom .ttf font for the "LIVES:" UI label.
#               Replaced SysFont with pygame.font.Font() using 04B_30__.ttf.
# - 05/27/2025: Implemented heart-based life system using full/empty heart sprites.
#               Added ui_font for HUD, load_hearts() method, and sprite group for hearts.
#               Updated reset_game() and draw_game() for visual life display.
# - 05/23/2025: Refactored for pylint/PEP8. Finalized launcher structure.
#               Added menu features: game mode, high score, pause, and navigation. - TR
# - 05/24/2025: Added keyboard input handler, level builder, surface maker,
#               dynamic block creation and removal logic in update(). - TR
# - 05/21/2025: Added game over state and replay functionality.
# - 05/20/2025: Integrated Paddle and Ball objects. - DS
#               Added window resizing support and sprite management.
# - 05/17/2025: Initial structure with basic menu and window setup. - DS
"""
import pygame
from game_objects.paddle import Paddle
from game_objects.ball import Ball
from core.settings import Settings
from input.keyboard_input import KeyboardInput
from utils.surface_maker import SurfaceMaker
from utils.sound_manager import SoundManager
from utils.heart_sprite import HeartSprite
from utils.sprite_loader import load_sprite_sheet
from levels.level_builder import LevelBuilder
from game_objects.highscore import HighScore


class Game:
    """Main controller for Breakout game."""

    def __init__(self, width=Settings.DEFAULT_WIDTH, height=Settings.DEFAULT_HEIGHT):
        """Initialize game window, state, and core objects."""
        pygame.init()  # pylint: disable=no-member
        self.width = width
        self.height = height

        self._init_display()
        self._init_fonts()
        self._init_state_variables()
        self._init_game_objects()
        self._init_surface_and_levels()
        self.reset_game()  # Always ensures game is reset on start

    def _init_display(self):
        """Set up the Pygame display window and base resolution settings."""
        flags = 0 if Settings.FIXED_RESOLUTION else pygame.RESIZABLE  # pylint: disable=no-member
        self.display = pygame.display.set_mode((self.width, self.height), flags)  # pylint: disable=no-member
        pygame.display.set_caption("Breakout Prototype")
        self.fullscreen = False  # Track whether the game is in fullscreen mode
        self.windowed_resolution = (self.width, self.height)  # Store initial windowed size
        self.clock = pygame.time.Clock()
        self.running = True
        # Load background tile
        bg_sheet = pygame.image.load("assets/sprites/Backround_Tiles.png").convert()
        tile_width, tile_height = 32, 96
        tile_x = 224  # 7th column (index 6)
        tile_y = 0
        #print(bg_sheet.get_width(), bg_sheet.get_height())

        self.background_tile = bg_sheet.subsurface(pygame.Rect(tile_x, tile_y, tile_width, tile_height)).copy()
        self.background_tile = pygame.transform.scale(self.background_tile, (self.width, self.height))

    def _init_fonts(self):
        """Load and assign fonts for UI elements."""
        self.font_path = "assets/Font/upheavtt.ttf"
        self.font_size = 48
        self.font = pygame.font.Font(self.font_path, self.font_size)
        self.ui_font = pygame.font.Font("assets/Font/04B_30__.ttf", 30)  # Classic Arcade Font for Lives

    def _init_state_variables(self):
        """Set initial menu state, input, audio, and score tracking."""
        self.settings_handler = Settings(self)  # Initialize settings handler
        self.keyboard_input = KeyboardInput(self)  # Initialize keyboard input handler
        self.input_handler = KeyboardInput(self)  # added input handler -TR
        self.state = "menu"  # 'menu' or 'play'
        self.sound_manager = SoundManager()
        self.sound_manager.play("menu_open")  # Menu open sound plays
        self.currentScore = 0

        # Initialize high score system - TR
        self.high_score = HighScore()
        self.high_score.initialize_db()

        self.menu_options = ["Start", "Game Mode", "High Score", "Settings", "Exit"]
        # added "Game Mode", "High Score", "Exit" options -TR
        self.selected_option = 0

        self.resolution_options = ["Volume", "Fullscreen", "1600x900", "1280x720", "Back"]
        # added resolution options
        self.selected_setting = 0

    def _init_game_objects(self):
        """Initialize paddle, ball, lives, and sprite groups."""
        self.all_sprites = pygame.sprite.Group()
        self.heart_sprites = pygame.sprite.Group()
        self.lives = [3]  # List so it's mutable and shared with Ball
        self.paddle = Paddle(self.width, self.height)
        self.ball = Ball(self.width, self.height, self.paddle, self.lives, self)
        self.all_sprites.add(self.paddle, self.ball)  # type: ignore

        # Calculate top margin and block sizes dynamically
        self.top_margin = int(self.height * Settings.TOP_MARGIN_RATIO)
        self.block_width = (self.width // 12) - Settings.GAP_SIZE
        self.block_height = (self.height // 20) - Settings.GAP_SIZE

        self.test_box_ratio = (0.3, 0.05)  # 30% width, 5% height of window
        self.test_box_color = (255, 100, 100)

    def _init_surface_and_levels(self):
        """Set up level-building systems and default level state."""
        self.surface_maker = SurfaceMaker()  # added surface maker -TR
        self.brick_sprites = load_sprite_sheet("assets/sprites/bricks.png")
        self.level_builder = LevelBuilder(self.brick_sprites)  # added level builder -TR
        self.current_level = 1
        self.blocks = pygame.sprite.Group()  # creates bricks on game start

    def reset_game(self):
        """Reset game state for replay."""
        if self.state == "play":
            pygame.mixer.music.stop()

        self.current_level = 1
        self.width, self.height = self.display.get_size()
        self.paddle = Paddle(self.width, self.height)
        self.ball = Ball(self.width, self.height, self.paddle, self.lives, self)
        self.all_sprites = pygame.sprite.Group(self.paddle, self.ball)  # type: ignore
        self.blocks = self.level_builder.build_level(self.current_level, self.all_sprites,
                                        self.width, self.height, max_rows=10)
        self.lives[0] = 3
        self.state = "menu"
        self.currentScore = 0
        self.scoreValue = 0
        self.load_hearts()

    def run(self):
        """Main game loop."""
        while self.running:
            self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(Settings.FPS)

    def handle_events(self):
        """Handle input and state transitions."""
        self.input_handler.handle()  # added input handler -TR

    def update(self):
        """Update game object positions and resize context."""
        self._handle_resize()

        if self.state == "play":
            keys = pygame.key.get_pressed()
            self.paddle.update(keys)
            self.ball.update()
            self._check_block_collisions()
            self._check_game_over()
            self._check_level_complete()

        # Update settings handler for held key behavior (e.g. volume slider) – DS
        if self.state == "settings":
            self.settings_handler.update()

    def _handle_resize(self):
        """Update internal width/height and apply to paddle/ball."""
        self.width, self.height = self.display.get_size()
        self.paddle.resize(self.width, self.height)
        self.ball.screen_width = self.width
        self.ball.screen_height = self.height

    def _check_block_collisions(self):
        """Handle block collision detection and response, one hit per frame."""
        hits = pygame.sprite.spritecollide(self.ball, self.blocks, dokill=False)
        if hits and self.ball.collision_cooldown == 0:
            # Damage and bounce off only the first block-ds
            block = hits[0]

            # Store previous position for directional collision detection
            prev_rect = self.ball.rect.copy()
            prev_rect.x -= self.ball.velocity.x
            prev_rect.y -= self.ball.velocity.y

            # Determine collision direction
            if prev_rect.right <= block.rect.left:  # Hit from left
                self.ball.velocity.x *= -1
            elif prev_rect.left >= block.rect.right:  # Hit from right
                self.ball.velocity.x *= -1
            elif prev_rect.bottom <= block.rect.top:  # Hit from top
                self.ball.velocity.y *= -1
            elif prev_rect.top >= block.rect.bottom:  # Hit from bottom
                self.ball.velocity.y *= -1
            else:
                self.ball.velocity.y *= -1

            block.damage()
            self.sound_manager.play("brick_hit")
            self.scoreValue = 100*self.ball.scoreMulti
            self.currentScore += self.scoreValue
            #Code to update speed
            self.ball.updateSpeed()
            self.ball.updateCombo()
            self.ball.collision_cooldown = 1
            

    def _check_game_over(self):
        """Transition to game over state if lives reach zero."""
        if self.lives[0] <= 0:
            pygame.mixer.music.stop()
            self.sound_manager.play("lose")  # play game over sound
            self.state = "game_over"

    def _check_level_complete(self):
        """Handle level progression when all blocks are destroyed."""
        # Check if all bricks are destroyed
        if len(self.blocks) == 0:
            self.current_level += 1
            if self.current_level > 10:
                self.current_level = 1  # Or game complete

            # Reset paddle and ball but keep score and lives
            self.paddle = Paddle(self.width, self.height)
            self.ball = Ball(self.width, self.height, self.paddle, self.lives, self)
            self.all_sprites = pygame.sprite.Group(self.paddle, self.ball)

            # Load new level
            self.blocks = self.level_builder.build_level(
                self.current_level, self.all_sprites, self.width, self.height, max_rows=10)

            # Play level-up sound (optional)
            self.sound_manager.play("menu_select")  # add level change sound?

            # debugging
            print(f"Level {self.current_level} started!")
            self.sound_manager.play("menu_select")  # Optional: level-up sound
            pygame.time.delay(500)  # Optional: short pause
        
    def draw(self):
        """Draw current game frame."""
        self.display.fill((30, 30, 30))
        if self.state == "menu":
            self.draw_menu()
        elif self.state == "play":
            self.draw_game()
        elif self.state == "pause":
            self.draw_pause() # added pause state -TR
        elif self.state == "high_score":
            self.draw_high_score()
        elif self.state == "game_mode":
            self.draw_game_mode()
        elif self.state == "settings":
            self.draw_settings()
        elif self.state == "game_over":
            self.draw_game_over()
        pygame.display.update()

    def draw_menu(self):
        """Render main menu screen.""" #updated menu - TR
        self.display.fill((30, 30, 30))
        title = self.font.render("BREAKOUT", True, (255, 255, 255))
        self.display.blit(title, title.get_rect(
            center=(self.width // 2, self.height // 2 - 100)))

        for index, option in enumerate(self.menu_options):
            color = (255, 255, 0) if index == self.selected_option else (
                180, 180, 180)
            text = self.font.render(option, True, color)
            self.display.blit(text, text.get_rect(
                center=(self.width // 2, self.height // 2 + index * 50)))
          
    def draw_settings(self):  # updated settings menu - DS
        """Render settings menu screen with selectable resolution options."""
        self.display.fill((20, 20, 40))
        title = self.font.render("Settings", True, (255, 255, 255))
        self.display.blit(title, title.get_rect(center=(self.width // 2, self.height // 2 - 140))) 

        #Resolution Options & volume slider –ds
        base_y = self.height // 2 - 80

        for index, option in enumerate(self.resolution_options):
            y = base_y + index * 45
            is_selected = self.selected_setting == index
            color = (255, 255, 0) if is_selected else (200, 200, 200)

            if option == "Volume":
                label = self.font.render("VOLUME", True, color)
                label_rect = label.get_rect(midleft=(self.width // 2 - 200, y))
                self.display.blit(label, label_rect)

                # volume slider next to label -ds
                vol = int(self.sound_manager.volume * 100)
                slider_width = 140
                slider_height = 20
                slider_x = label_rect.right + 10
                slider_y = y - slider_height // 2

                # draw slider -ds
                pygame.draw.rect(self.display, (80, 80, 80), (slider_x, slider_y, slider_width, slider_height))
                pygame.draw.rect(self.display, (0, 200, 0), (slider_x, slider_y, slider_width * vol // 100, slider_height))

                # % label aligned to slider -ds
                percent_text = self.font.render(f"{vol}%", True, (255, 255, 255))
                percent_y = label_rect.centery - percent_text.get_height() // 2
                self.display.blit(percent_text, (slider_x + slider_width + 10, percent_y))

            else:
                text = self.font.render(option, True, color)
                self.display.blit(text, text.get_rect(center=(self.width // 2, y)))

        note = self.font.render("Press ESC to return", True, (160, 160, 160))
        note_y = base_y + len(self.resolution_options) * 45 + 10
        self.display.blit(note, note.get_rect(center=(self.width // 2, note_y)))

    def draw_pause(self):
        """Render pause screen."""
        pause_text = self.font.render("Paused", True, (255, 255, 255))
        resume_text = self.font.render(
            "Press ENTER to Resume", True, (200, 200, 200))
        menu_text = self.font.render(
            "Press ESC to Return to Menu", True, (200, 200, 200))
        self.display.blit(pause_text, pause_text.get_rect(
            center=(self.width // 2, self.height // 2 - 60)))
        self.display.blit(resume_text, resume_text.get_rect(
            center=(self.width // 2, self.height // 2)))
        self.display.blit(menu_text, menu_text.get_rect(
            center=(self.width // 2, self.height // 2 + 40)))

    def draw_high_score(self): # add high score -tr
        """Render high score screen."""
        # Placeholder for high score display
        self.display.fill((20, 20, 40))
        title = self.font.render("High Scores", True, (255, 255, 255))
        self.display.blit(title, title.get_rect(center=(self.width // 2, 60)))
        # High score entries
        scores = self.high_score.get_high_scores()
        for i, (name, score) in enumerate(scores):
            line = f"{i + 1}. {name} - {score}"
            surf = self.font.render(line, True, (200, 200, 200))
            rect = surf.get_rect(center=(self.width // 2, 120 + i * 30))
            self.display.blit(surf, rect)

        # Instruction to exit
        note = self.font.render("Press ESC to return", True, (160, 160, 160))
        self.display.blit(note, note.get_rect(center=(self.width // 2, self.height - 60)))

    def draw_game_mode(self): # add game modes -tr
        """Render high score screen."""
        # Placeholder for high score display
        self.display.fill((20, 20, 40))
        title = self.font.render("Game Modes", True, (255, 255, 255))
        note = self.font.render("Press ESC to return", True, (200, 200, 200))
        self.display.blit(title, title.get_rect(
            center=(self.width // 2, self.height // 2 - 40)))
        self.display.blit(note, note.get_rect(
            center=(self.width // 2, self.height // 2 + 20)))

    def draw_game(self):
        """Render all game objects during play."""
        # Use actual window size to calculate tile coverage
        window_width, window_height = pygame.display.get_surface().get_size()
        tile_w, tile_h = self.background_tile.get_width(), self.background_tile.get_height()

        cols = window_width // tile_w + 1
        rows = window_height // tile_h + 1

        # Draw tiles to the display surface
        for y in range(rows):
            for x in range(cols):
                self.display.blit(self.background_tile, (x * tile_w, y * tile_h))

        # Draw paddle and ball
        self.all_sprites.draw(self.display)
        self.blocks.draw(self.display)

        # Clear heart display area before drawing
        # pygame.draw.rect(self.display, (30, 30, 30), pygame.Rect(10, 10, 300, 40))

        # Draw "LIVES:" label
        lives_label = self.ui_font.render("LIVES:", True, (255, 215, 0))
        self.display.blit(lives_label, (10,20))

        # Draw heart icons manually
        for heart in self.heart_sprites:
            self.display.blit(heart.image, heart.rect)

        # Draw score
        score_text = self.font.render(f"Score: {self.currentScore}", True, (255, 255, 255))
        score_rect = score_text.get_rect(topright=(self.width - 20, 10))
        self.display.blit(score_text, score_rect)

        self.paddle.rect.bottom = self.height - 40

    def draw_game_over(self):
        """Render game over screen and handle high score logic."""
        self.display.fill((0, 0, 0))
        if self.high_score.qualifies_for_high_score(self.currentScore):
            self._handle_high_score_flow()
        else:
            self._draw_standard_game_over()
            
    def _handle_high_score_flow(self):
        """Prompt initials, save, and show high score screen."""
        initials = self.high_score.get_player_name(self.display)
        if initials:
            self.high_score.save_score(initials, self.currentScore)
            self._draw_high_score_board()

    def _draw_high_score_board(self):
        """Display top 10 high scores after entry."""
        self.display.fill((0, 0, 0))
        title = self.font.render("HIGH SCORES", True, (255, 255, 255))
        self.display.blit(title, title.get_rect(center=(self.width // 2, 60)))

        scores = self.high_score.get_high_scores()
        for i, (name, score) in enumerate(scores):
            entry = f"{i + 1}. {name} - {score}"
            surf = self.font.render(entry, True, (200, 200, 200))
            rect = surf.get_rect(center=(self.width // 2, 120 + i * 30))
            self.display.blit(surf, rect)

        msg = self.font.render("Press any key to return to menu", True, (150, 150, 150))
        self.display.blit(msg, msg.get_rect(center=(self.width // 2, self.height - 60)))

        pygame.display.update()

        # Wait for input
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    return
                if event.type == pygame.KEYDOWN:
                    self.reset_game()
                    self.state = "menu"
                    return
                
    def _draw_standard_game_over(self):
        """Basic game over screen when no high score is earned."""
        over = self.font.render("GAME OVER", True, (255, 0, 0))
        prompt = self.font.render("Press ENTER to Retry or ESC to Quit", True, (200, 200, 200))

        self.display.blit(over, over.get_rect(center=(self.width // 2, self.height // 2 - 40)))
        self.display.blit(prompt, prompt.get_rect(center=(self.width // 2, self.height // 2 + 40)))
        pygame.display.update()

    
        
    #Draw score save screen
    def draw_score_save(self):
        score_display_text = self.font.render(f"Score: {self.currentScore}", True, (255, 255, 255))
        self.display.blit(score_display_text, score_display_text.get_rect(
            center=(self.width // 2, self.height // 2 - 40)))
        request_text = self.font.render("Please enter your name", True, (255, 255, 255))
        self.display.blit(request_text, request_text.get_rect(
            center=(self.width // 2, self.height // 2)))
        name_input = self.font.render(f"{self.input_handler.nameInput}", True, (255, 255, 255))
        self.display.blit(name_input, name_input.get_rect(
            center=(self.width // 2, self.height // 2 + 40)))
        
    def addScore(self):
        self.highscore.add_score(self.input_handler.nameInput, self.currentScore)

    def load_hearts(self):
        """Display full and empty hearts based on current lives."""
        self.heart_sprites.empty()

        total_lives = 3

        # Re-render the LIVES label to measure its width
        lives_label = self.ui_font.render("LIVES:", True, (255, 215, 0))
        label_width = lives_label.get_width()

        base_x = 10 + label_width + 10
        y = 20

        for i in range(total_lives):
            img_path = "assets/hearts/heart_full.png" if i < self.lives[0] else "assets/hearts/heart_empty.png"
            sprite = HeartSprite(img_path, (base_x + i * 40, y), scale=1.3)
            self.heart_sprites.add(sprite)

    def update_font(self):
        """Update font size dynamically based on screen resolution."""
        scale_factor = self.height / Settings.DEFAULT_HEIGHT
        self.font_size = int(48 * scale_factor)
        self.font = pygame.font.Font(self.font_path, self.font_size)
