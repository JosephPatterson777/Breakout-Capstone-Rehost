"""
# game_objects/ball.py
# CMSC 495 - Capstone Project
# Ball class for Breakout game
# Date: 05/20/2025
#
# Last Modified: 06/14/2025 by David Seiler
#
# Description:
# This module defines the Ball class, responsible for handling ball movement,
# wall and paddle collision logic, paddle-based bounce physics, and life deduction on misses.
#
# Change Log:
# - 06/25/2025: Added sprite to ball - ds
# - 06/14/2025: Added collision_cooldown mechanic to prevent multiple hits on a single block collision. - DS
# - 06/01/2025: Cleaned up life decrement logic and confirmed proper heart syncing on ball miss. - DS
# - 05/28/2025: Adjusted initial and respawn ball speed to 6; changed ball color to white. - JP
# - 05/27/2025: Added call to self.game.load_hearts() to sync heart visuals with life loss. - RF
# - 05/25/2025: Reworked paddle/ball angle physics; added dynamic bounce angles based on hit position. - JP
# - 05/21/2025: Added lives parameter to Ball constructor for shared tracking; reset method enhanced. - RF
# - 05/20/2025: Created initial version, added paddle collision, reset logic, and wall bounce. - DS
"""

import pygame

class Ball(pygame.sprite.Sprite):
    """Ball that bounces around the screen and interacts with the paddle."""
    def __init__(self, screen_width, screen_height, paddle, lives, game):
        """
        Initialize the ball object.

        Args:
            screen_width (int): Width of the game window.
            screen_height (int): Height of the game window.
            paddle (Paddle): Reference to the paddle for collision handling.
        lives (list[int]): A one-element list tracking player lives.
        """
        super().__init__()
        self.active = False
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.paddle = paddle
        self.lives = lives  # Mutable list [lives_left]
        self.game = game
        self.radius = 16
        self.color = (255, 50, 50)
        sheet = pygame.image.load("assets/sprites/paddles_and_balls.png").convert_alpha()
        x, y = 32 * 5, 16 * 4  # x = 80, y = 64
        frame_w, frame_h = 16, 16

        self.image = sheet.subsurface(pygame.Rect(x, y, frame_w, frame_h)).copy()
        self.image = pygame.transform.scale(self.image, (self.radius * 2, self.radius * 2))
        self.rect = self.image.get_rect(midbottom=paddle.rect.midtop)
        self.last_rect = self.rect.copy()
        self.rect.y -= 20
        self.ballSpeed = 6
        self.comboCount = 0
        self.scoreMulti = 1
        self.velocity = pygame.Vector2(6, -self.ballSpeed)
        self.collision_cooldown = 0  # cooldown in frames

    def update(self):
        """Update ball position and handle collisions."""
        if not self.active:
            self.rect.midbottom = self.paddle.rect.midtop
            return
        
        if self.collision_cooldown > 0: #added cooldown for collison -ds
            self.collision_cooldown -= 1
        
        self.last_rect = self.rect.copy()
        # Ball is active, move it
        self.rect.x += self.velocity.x
        self.rect.y += self.velocity.y

        # Bounce off walls
        if self.rect.left <= 0:
            self.rect.left = 0
            self.velocity.x = abs(self.velocity.x)  # force right
            self.game.sound_manager.play("blip")
        elif self.rect.right >= self.screen_width:
            self.rect.right = self.screen_width
            self.velocity.x = -abs(self.velocity.x)  # force left
            self.game.sound_manager.play("blip")

        if self.rect.top <= 0:
            self.velocity.y *= -1
            self.game.sound_manager.play("blip")

        # Check if ball hits bottom and misses the paddle
        if self.rect.bottom >= self.screen_height:
            if not self.rect.colliderect(self.paddle.rect):
                if self.lives[0] > 0:
                    self.lives[0] -= 1
                    self.game.sound_manager.play("hurt")
                    self.game.load_hearts()
                    self.comboCount = 0
                    self.scoreMulti = 1
                self.reset()

        # Paddle collision (bounce and angle)
        if self.rect.colliderect(self.paddle.rect):
            came_from_above = self.last_rect.bottom <= self.paddle.rect.top
            if came_from_above and self.velocity.y > 0:
                self.rect.bottom = self.paddle.rect.top
                self.velocity.y *= -1
                self.game.sound_manager.play("blip")
                # Angle the bounce based on hit location
                # Hitlocation used to determine position paddle is struck
                hitLocation = (self.rect.centerx - self.paddle.rect.centerx)
                if(hitLocation <= -(self.paddle.rect.width * 3/10)):
                    offset = -.6
                elif(hitLocation <= -(self.paddle.rect.width * 2/10)):
                    offset = -.45
                elif(hitLocation <= -(self.paddle.rect.width * 1/10)):
                    offset = -.30
                elif(hitLocation <= (self.paddle.rect.width * 1/10)):
                    offset = (self.velocity.x/5) #middle hit returns offset of angle recieved
                elif(hitLocation <= (self.paddle.rect.width * 2/10)):
                    offset = .30
                elif(hitLocation <= (self.paddle.rect.width * 3/10)):
                    offset = .45
                else:
                    offset = .6
                self.velocity.x = offset * 5  # max horizontal speed tweak

    def reset(self):
        """Reset ball to default position and reduce lives."""
        self.active = False
        self.rect.midbottom = self.paddle.rect.midtop
        self.velocity = pygame.Vector2(6, -self.ballSpeed)
    
    #New Function to update ball speed accurately
    def updateSpeed(self):
        if(self.ballSpeed < 10):
            self.ballSpeed += .5
        if(self.velocity.y < 0):
            self.velocity.y = -self.ballSpeed
        elif(self.velocity.y > 0):
            self.velocity.y = self.ballSpeed
    
    #New Function to update score combo
    def updateCombo(self):
        self.comboCount += 1
        if(self.comboCount == 5):
            self.scoreMulti = 2
        elif(self.comboCount == 10):
            self.scoreMulti = 3
        elif(self.comboCount == 20):
            self.scoreMulti = 5
