import pygame
from pygame.sprite import Sprite

class Ship(Sprite):
    '''A class to manage the ship'''

    def __init__(self, ai_game):
        '''Initialize the ship and set its starting point'''
        super().__init__()
        self.screen = ai_game.screen
        self.screen_rect = ai_game.screen.get_rect()
        self.settings = ai_game.settings


        #Load the ship as BMP and set a transparent background color
        self.image = pygame.image.load('images/ship.bmp').convert()
        # Scale the image to reduce its size (adjust the factor as needed)
        scale_factor = 0.25  # 0.5 means half size, 0.75 means 75% size, etc.
        new_width = int(self.image.get_width() * scale_factor)
        new_height = int(self.image.get_height() * scale_factor)
        self.image = pygame.transform.scale(self.image, (new_width, new_height))
        self.image.set_colorkey((255, 255, 255))
        self.rect = self.image.get_rect()

        #store a decimal value for the ship's horizontal position
        self.x = float(self.rect.x)
        
        #Movement flag
        self.moving_right = False
        self.moving_left = False

        #Start each new ship at the bottom center of the screen
        self.rect.midbottom = self.screen_rect.midbottom


    def blitme(self):
        '''Draw the ship at its current location'''
        self.screen.blit(self.image, self.rect)


    def update(self):
        '''Update the ship's position based on the movement flag'''
        if self.moving_right and self.rect.right < self.screen_rect.right:
            self.x += self.settings.ship_speed

        if self.moving_left and self.rect.left > 0:
            self.x -= self.settings.ship_speed

        self.rect.x = self.x


    def center_ship(self):
        '''Center the ship on the screen'''
        self.rect.midbottom = self.screen_rect.midbottom
        self.x = float(self.rect.x)