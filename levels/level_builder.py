# created by: Trevor Rudd
# date: 05/24/2025
# last modified: 06/21/2025 by David Seiler
# description: This module contains the LevelBuilder class, which is responsible
# for creating levels in the game.
# Changed block_type values to ints that correspond to the health value of block type
# 05/24/2025: Initial version created by Trevor Rudd.
# 05/28/2025: Updated block positioning logic to scale dynamically with screen size,
#             added support for variable block width/height passed to Block class. -DS
# 06/21/2025: Added `calculate_block_size()` for responsive block dimensions. - DS  
# 06/21/2025: Added `_parse_level()` for cleaner string-to-grid conversion. - DS  
# 06/21/2025: Overhauled `build_level()` to fully support dynamic layouts. - DS

import pygame
from game_objects.block import Block

from core.settings import Settings

class LevelBuilder:
    """Handles creation of multiple levels for Breakout."""
    def __init__(self, brick_sprites):
        """Initialize the LevelBuilder with a SurfaceMaker instance."""
        #self.surface_maker = surface_maker
        self.brick_sprites = brick_sprites

    def build_level(self, level_number, all_sprites_group, screen_width, screen_height, max_rows=None):
        """Build and return bricks for a given level."""
        layout = self._get_level_layout(level_number)

        block_width, block_height = self.calculate_block_size(screen_width, screen_height, layout, max_rows)
        bricks = pygame.sprite.Group()

        for row_index, row in enumerate(layout):
            row_length = len(row)
            total_width = row_length * block_width + (row_length - 1) * Settings.GAP_SIZE
            x_offset = (screen_width - total_width) // 2

            for col_index, block_type in enumerate(row):
                if block_type == "":
                    continue

                x = x_offset + col_index * (block_width + Settings.GAP_SIZE)
                total_height = len(layout) * block_height + (len(layout) - 1) * Settings.GAP_SIZE
                y_offset = ((screen_height - total_height) * 0.25)
                y_offset = max(50, y_offset - 40)

                y = y_offset + row_index * (block_height + Settings.ROW_SPACING)

                Block(
                int(block_type), (x, y),
                [all_sprites_group, bricks],
                self.brick_sprites,
                block_width, block_height
            )

        return bricks

    @staticmethod
    def calculate_block_size(screen_width, screen_height, layout, max_rows=None) -> tuple[int, int]:
        """Calculate block size using screen and layout dimensions while preserving aspect ratio."""
        col_count = len(layout[0])
        row_count = len(layout)

        total_gap_width = (col_count - 1) * Settings.GAP_SIZE
        max_block_width = (screen_width - total_gap_width) // col_count

        effective_rows = max_rows if max_rows else row_count
        usable_height = screen_height * 0.75
        total_spacing = (effective_rows - 1) * Settings.ROW_SPACING
        max_block_height = (usable_height - total_spacing) // effective_rows

        # Desired aspect ratio (e.g., 2.5:1 width to height)
        aspect_ratio = 1.75
        block_height = min(max_block_height, int(max_block_width / aspect_ratio))
        block_width = int(block_height * aspect_ratio)

        return block_width, block_height

    def _parse_level(self, layout):
        char_map = {
            "0": 0, "1": 1, "2": 2, "3": 3,
            "4": 4, "5": 5, "6": 6, "7": 7,
            " ": ""
        }

        max_length = max(len(row) for row in layout)
        padded_layout = [row.ljust(max_length) for row in layout]

        parsed = [[char_map.get(c, "") for c in row] for row in padded_layout]
        return parsed

    def _get_level_layout(self, level_number):
        """Return a grid layout for the requested level."""
        levels = {
            1: self._parse_level([
                "    11111111    ",
                "   11      11   ",
                "  1  1    1  1  ",
                "  1          1  ",
                "  1   2  2   1  ",
                "  1          1  ",
                "  1  333333  1  ",
                "  1   3  3   1  ",
                "   11      11   ",
                "    11111111    ",
                "                ",
                "                ",
            ]),
            2: self._parse_level([
                "    11111111    ",
                "   1        1   ",
                "  1 33333333 1  ",
                " 1 3 222222 3 1 ",
                "1 33 111111 33 1",
                " 1 3 222222 3 1 ",
                "  1 33333333 1  ",
                "   1        1   ",
                "    11111111    ",
                "                ",
                "   0        0   ",
            ]),
            3: self._parse_level([
                "       3333       ",
                "     33    33     ",
                "   33        33   ",
                "  3            3  ",
                " 3  222   222   3 ",
                " 3  2     2     3 ",
                " 3   2     2    3 ",
                " 3              3 ",
                " 3     11111    3 ",
                " 3    1     1   3 ",
                "  3   1111111  3  ",
                "   3          3   ",
                "    333    333    ",
                "       3333       ",
                "                  ",
            ]),
            4: self._parse_level([
                "         1        ",
                "        121       ",
                "       12 21      ",
                "      12   21     ",
                "     12     21    ",
                "    12       21   ",
                "   12         21  ",
                "        222       ",
                "        222       ",
                "        222       ",
                "                  ",
            ]),
            5: self._parse_level([
                " 1 1 1 1 1 1 1 1 ",
                "                ",
                "  2 2 2 2 2 2 2  ",
                "                ",
                "   3 3 3 3 3 3   ",
                "                ",
                "    1 1 1 1 1    ",
                "                ",
                "     2 2 2 2     ",
                "                ",
                "      3 3 3      ",
            ]),
            6: self._parse_level([
                " 1 2 1 2 1 2 1 2 ",
                " 2 1 2 1 2 1 2 1 ",
                " 1 2 1 2 1 2 1 2 ",
                " 2 1 2 1 2 1 2 1 ",
                " 1 2 1 2 1 2 1 2 ",
                " 2 1 2 1 2 1 2 1 ",
                " 1 2 1 2 1 2 1 2 ",
                "                 ",
                "                 ",
            ]),
            7: self._parse_level([
                "   11111111   ",
                "    122221    ",
                "     1331     ",
                "      14      ",
                "     1331     ",
                "    122221    ",
                "   11111111   ",
                "              ",
            ]),
            8: self._parse_level([
                "     4444     ",
                "   4      4   ",
                "  4   55   4  ",
                " 4    5     4 ",
                " 4          4 ",
                "  4        4  ",
                "   4      4   ",
                "     4444     ",
            ]),
            9: self._parse_level([
                " 1    2    3  ",
                " 1    2    3  ",
                "              ",
                " 4    5    1  ",
                " 4    5    1  ",
                "              ",
                " 1    3    2  ",
                "              ",
            ]),
            10: self._parse_level([
                "    1   1     1     1     ",
                "    1   1     1 1 1 1     ",
                "    1   1     1  1  1     ",
                "    1   1     1  1  1     ",
                "    1   1     1     1     ",
                "    11111     1     1     ",
                "                          ",
                "      2222     3333       ",
                "     2         3          ",
                "     2  2 2    3          ",
                "     2   2     3          ",
                "      2222     3333       ",
                "                          ",
                " 2222   0000   2222   5555",
                "2    2  0  0  2    2  5   ",
                "   22   0  0     22   5555",
                "  2     0  0    2        5",
                "222222  0000  222222  5555",
            ]),
        }   
        return levels.get(level_number, levels[1])  # fallback to level 1