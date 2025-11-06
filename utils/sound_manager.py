# utils/sound_manager.py
# CMSC 495 - Capstone Project
# SoundManager class for Breakout game
# Date: 05/25/2025
#
# Last Modified: 06/21/2025 by David Seiler
#
# Description:
# This module defines the SoundManager class responsible for loading and
# playing sound effects used throughout the game. It automatically loads all
# .wav files from the assets/sounds directory and allows sounds to be triggered
# by filename (without the extension).
#
# Change Log:
# - 06/21/2025: Changed initial volume to 25% -ds
# - 05/25/2025: Initial version created by David Seiler.

import os
import pygame

class SoundManager:
    """Handles loading and playing sound effects."""

    def __init__(self):
        """Initialize the sound manager and load all .wav files."""
        self.sounds = {}
        self.volume = 0.25  # Default to 25% volume (no more jumpscares)-ds
        self.load_sounds()

    def load_sounds(self):
        """Load all .wav files from the assets/sounds directory."""
        sound_dir = os.path.join("assets", "sounds")
        for filename in os.listdir(sound_dir):
            if filename.endswith(".wav"):
                name = os.path.splitext(filename)[0]
                path = os.path.join(sound_dir, filename)
                self.sounds[name] = pygame.mixer.Sound(path)
                self.sounds[name].set_volume(self.volume)  # Set initial volume -ds

    def play(self, name):
        """
        Play a sound by name (filename without extension).
        Logs a warning if the sound is not found.
        """
        sound = self.sounds.get(name)
        if sound:
            sound.play()
        else:
            print(f"[SoundManager] Warning: Sound '{name}' not found.")

    def set_volume(self, value):
        """Set and apply master volume (0.0 to 1.0)."""
        self.volume = round(max(0.0, min(1.0, value)), 2)
        for sound in self.sounds.values():
            sound.set_volume(self.volume)
        pygame.mixer.music.set_volume(self.volume)