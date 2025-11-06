#created by: Trevor Rudd
# date: 05/24/2025
# last modified: 05/24/2025 by Trevor Rudd
# description: This module contains the HighScore class, which is responsible
# for managing high scores in the game.

import pygame
import sqlite3

class HighScore:
    """Handles high score management for the game."""
    #place holder for high score class - for joeseph
    # this will be used to store high scores and display them

    def __init__(self):
        self.score = 0
        self.font = pygame.font.Font("assets/Font/upheavtt.ttf", 20)
        self.Current_Score = self.font.render(f'Score: {self.score}', True, (0, 255, 0))

    def initialize_db(self):
        """ Initialize HS database"""
        conn = sqlite3.connect("breakout.db")
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS high_scores (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            player_name TEXT NOT NULL,
            score INTEGER NOT NULL,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP 
            )
        """)
        conn.commit()
        conn.close()

    def get_player_name(self, screen, prompt="NEW HIGH SCORE! ENTER INITIALS: "):
        """Get Player name input"""
        input_box = pygame.Rect(screen.get_width() // 2 - 75, 120, 150, 60)
        color = pygame.Color('gold')
        initials = ''
        clock = pygame.time.Clock()

        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    return None
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RETURN and len(initials) == 3:
                        return initials
                    elif event.key == pygame.K_BACKSPACE and initials:
                        initials = initials[:-1]
                    elif event.unicode.isalpha() and len(initials) < 3:
                        initials += event.unicode.upper()

            screen.fill((0, 0, 0))

            # Prompt (centered above input box)
            prompt_surf = self.font.render(prompt, True, (255, 255, 255))
            screen.blit(prompt_surf, prompt_surf.get_rect(center=(screen.get_width() // 2, 70)))

            # Input box with initials
            pygame.draw.rect(screen, color, input_box, 2)
            initials_surf = self.font.render(initials, True, color)
            screen.blit(initials_surf, initials_surf.get_rect(center=input_box.center))

            # High scores below, centered
            high_scores = self.get_high_scores()
            start_y = input_box.bottom + 40
            for i, (name, score) in enumerate(high_scores):
                entry = f"{i + 1}. {name} - {score}"
                entry_surf = self.font.render(entry, True, (200, 200, 200))
                entry_rect = entry_surf.get_rect(center=(screen.get_width() // 2, start_y + i * 30))
                screen.blit(entry_surf, entry_rect)

            pygame.display.flip()
            clock.tick(30)

    def get_high_scores(self):
        """Get highscores and store into breakout.db"""
        conn = sqlite3.connect("breakout.db")
        cursor = conn.cursor()
        cursor.execute("SELECT player_name, score FROM " \
        "high_scores ORDER BY score DESC, " \
        "timestamp ASC LIMIT 10")
        results = cursor.fetchall()
        conn.close()
        return results

    def qualifies_for_high_score(self, score):
        """Check if user qualifies for HS"""
        scores = self.get_high_scores()
        if len(scores) < 10:
            return True
        return score > scores[-1][1]  # Compare to the 10th place score
    
    def save_score(self, player_name, score):
        """Commit HS with Player name to DB"""
        conn = sqlite3.connect("breakout.db")
        cursor = conn.cursor()
        cursor.execute("INSERT INTO high_scores (player_name, score) VALUES (?, ?)", (player_name, score))
        conn.commit()

        # Enforce top 10
        cursor.execute("""
            DELETE FROM high_scores
            WHERE id NOT IN (
                SELECT id FROM high_scores ORDER BY score DESC, timestamp ASC LIMIT 10
            )
        """)
        conn.commit()
        conn.close()