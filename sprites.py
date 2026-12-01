import pygame
from settings import *
from math import atan2, tau, pi, hypot, cos
from collections import deque
import os

class Spriteobject: #this is not really used in the game it is just inherited into other classes that are used such as the animated sprites, and then npc 
    def __init__(self, game, path='fireball1.png', pos=(20, 1.5), scale=0.7, shift=0.27):
        self.game = game
        self.player = game.player
        self.x, self.y = pos
        self.image = pygame.image.load(path).convert_alpha()
        self.image_w = self.image.get_width()
        self.image_half_width = self.image.get_width() //2
        self.image_ratio = self.image_w / self.image.get_height()
        self.dx, self.dy, self.theta, self.screen_x, self.dist, self.norm_dist = 0, 0, 0, 0, 1, 1
        self.sprite_half_width = 0
        self.sprite_scale = scale
        self.sprite_height_shift = shift
        
    def get_sprite_projection(self):
        proj = screen_dist / self.norm_dist * self.sprite_scale
        proj_width, proj_height = proj*self.image_ratio, proj
        
        image = pygame.transform.scale(self.image, (proj_width, proj_height))
        
        self.sprite_half_width = proj_width // 2
        height_shift = proj_height * self.sprite_height_shift
        pos = self.screen_x - self.sprite_half_width, half_h - proj_height // 2 + height_shift
        
        self.game.raycasting.objects_to_render.append((self.norm_dist, image, pos))
        
    def get_sprite(self):
        dx = self.x - self.player.x
        dy = self.y - self.player.y
        self.dx, self.dy = dx, dy
        self.theta = atan2(dy,dx)
        
        delta = self.theta - self.player.angle
        if (dx > 0 and self.player.angle > pi) or (dx < 0 and dy < 0):
            delta += tau
            
        delta_rays = delta / delta_angle
        self.screen_x = (half_num_rays + delta_rays) * scale
        
        self.dist = hypot(dx,dy)
        self.norm_dist = self.dist*cos(delta)
        if -self.image_half_width < self.screen_x < (W + self.image_half_width) and self.norm_dist > .5:
            self.get_sprite_projection()
    
    def update(self):
        self.get_sprite()
#         ****inspired****
class Animated_sprites(Spriteobject): #this is a class that is very similar to the original sprite class, but cycles through several pngs to give an animation
    def __init__(self, game, path='animatedtest/0.png', pos=(11.5, 3.5), scale=0.8, shift=.15, animation_time=120):
        super().__init__(game, path, pos, scale, shift)
        self.animation_time = animation_time
        self.path = path.rsplit('/', 1)[0]
        self.images = self.get_images(self.path)
        self.animation_time_prev = pygame.time.get_ticks()
        self.animation_trigger = 0
        
    def update(self):
        super().update()
        self.check_animation_time()
        self.animate(self.images)
        
    def animate(self, images):
        if self.animation_trigger:
            images.rotate(-1)
            self.image = images[0]
        
    def check_animation_time(self):
        self.animation_trigger = 0
        time_now = pygame.time.get_ticks()
        if time_now - self.animation_time_prev > self.animation_time:
            self.animation_time_prev = time_now
            self.animation_trigger = 1
        
    def get_images(self, path):
        images = deque()
        for file_name in os.listdir(path):
            if os.path.isfile(os.path.join(path, file_name)):
                img = pygame.image.load(path + '/' + file_name).convert_alpha()
                images.append(img)
        return images
        
        
        
        
        
        