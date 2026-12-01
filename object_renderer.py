import pygame
from settings import *


class Objectrenderer: #****inspired****
    def __init__(self, game):
        self.game = game
        self.screen = game.screen
        self.wall_textures = self.load_wall_textures()
        self.hrect = pygame.Rect(10, 10, 150, 20)
        
    def draw(self): #this is just a draw method that calls each item to be drawn so that in the "main" it can all be called at once
        self.draw_bg()
        self.render_game_objects()
        self.healthbar()
        
    def healthbar(self): #this is just a really simple pretty little healthbar
        actual_health = self.game.player.health / player_max_health *150
        life = pygame.Rect(10, 10, actual_health, 20)
        pygame.draw.rect(self.screen, (200,0,0), self.hrect)
        pygame.draw.rect(self.screen, (0, 200, 0), life)
        pygame.draw.rect(self.screen, (180, 180, 180), self.hrect, 3)
    
        
    def draw_bg(self):
        pygame.draw.rect(self.screen, floor_color, (0, half_h, W, H))
        pygame.draw.rect(self.screen, sky_color, (0, 0, W, half_h))
        
    def render_game_objects(self):
        list_objects = sorted(self.game.raycasting.objects_to_render, key=lambda t: t[0], reverse=1) #this sorts the walls/ things being rendered so that the further ones are blited first.
        for depth, image, pos in list_objects:
            self.screen.blit(image, pos)
    
    @staticmethod#this is a neat thing I learned from the turtorial it acts as a lets this function act as a stand alone function
    def get_texture(path, res=(texture_size, texture_size)):# but without changing the original class (its like a math operation).
        texture = pygame.image.load(path).convert_alpha()
        return pygame.transform.scale(texture, res)
    
    def load_wall_textures(self): # this is just a dictionary that stores what number corresponds to what texture
        return{
            1:self.get_texture('redbrickwall.png'),
            2:self.get_texture('greybrickwall.png'),
            3:self.get_texture('metalwall.png')
        }
