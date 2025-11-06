# created by trevor rudd
# date: 05/24/2025
# last modified: 05/24/2025 by Trevor Rudd
# description: This module contains the SurfaceMaker class, which is responsible
# for creating surfaces for the game. It provides a method to create a surface
# with a specified color and size, and another method to create a surface with
# a specified color and size, and then blit it onto another surface.

import pygame


class SurfaceMaker:
    """
    Generates and returns Pygame surfaces with consistent visual styling.
    Useful for bricks, buttons, paddles, and other colored rectangles.
    """

    def get_surf(self, color, size, border_width=0, border_color=(0, 0, 0), alpha=None):
        """
        Create a colored surface with optional border and alpha.

        Args:
            color (str or tuple): RGB tuple or color name.
            size (tuple): (width, height) of the surface.
            border_width (int): Width of optional border in pixels.
            border_color (tuple): RGB color of the border.
            alpha (int): Optional transparency (0–255). None = fully opaque.

        Returns:
            pygame.Surface: The generated surface.
        """
        surface = pygame.Surface(size, pygame.SRCALPHA)

        # Convert color if needed
        fill_color = pygame.Color(color)
        if alpha is not None:
            fill_color.a = alpha

        surface.fill(fill_color)

        if border_width > 0:
            pygame.draw.rect(surface, border_color, surface.get_rect(), border_width)

        return surface

    def get_gradient_surf(self, color1, color2, size, vertical=True):
        """
        Create a vertical or horizontal gradient surface.

        Args:
            color1 (tuple): Start color (RGB).
            color2 (tuple): End color (RGB).
            size (tuple): (width, height).
            vertical (bool): Gradient direction.

        Returns:
            pygame.Surface: Gradient surface.
        """
        width, height = size
        surface = pygame.Surface(size)
        for i in range(height if vertical else width):
            ratio = i / (height if vertical else width)
            r = color1[0] + (color2[0] - color1[0]) * ratio
            g = color1[1] + (color2[1] - color1[1]) * ratio
            b = color1[2] + (color2[2] - color1[2]) * ratio
            color = (int(r), int(g), int(b))
            if vertical:
                pygame.draw.line(surface, color, (0, i), (width, i))
            else:
                pygame.draw.line(surface, color, (i, 0), (i, height))
        return surface