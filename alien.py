import pygame
from pygame.sprite import Sprite

class Alien(Sprite):
    '''A class to represent a single alien in a fleet'''
    def __init__(self, ai_game):
        '''Initialize the alien and set it's starting position'''
        super().__init__()
        self.screen = ai_game.screen
        self.settings = ai_game.settings

        #load the alien image as BMP and set a transparent background color
        self.image = pygame.image.load('images/alien.bmp').convert()
        # Scale the alien to make it smaller
        scale_factor = 0.15
        new_width = int(self.image.get_width() * scale_factor)
        new_height = int(self.image.get_height() * scale_factor)
        self.image = pygame.transform.scale(self.image, (new_width, new_height))
        self.image.set_colorkey((255, 255, 255))
        self.rect = self.image.get_rect()

        #start each new alien at the top left of the screen
        self.rect.x = self.rect.width
        self.rect.y = 0

        #stores the alien's exact horizontal position
        self.x = float(self.rect.x)


    def check_edges(self):
        '''Return True if alien is at the edge of screen'''
        screen_rect = self.screen.get_rect()
        if self.rect.right >= screen_rect.right or self.rect.left <= 0:
            return True


    def update(self):
        '''Move the alien right or left'''
        self.x += (self.settings.alien_speed * self.settings.fleet_direction)
        self.rect.x = self.x

    
        