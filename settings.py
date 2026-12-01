#This is really just a convienient place to store everything for the game
import pygame
from math import pi, tan
pygame.init()

RES = W, H = 1000, 650
half_w = W//2
half_h = H//2
FPS = 120

player_pos = 1.5, 5
player_angle = 0
player_speed = .004
player_rot_speed = .002
player_size_scale = 60
player_max_health = 100

npcs = 10
kills = 9

floor_color = (30,30,30)
sky_color = (100,100,190)

FOV = pi/3
half_FOV = FOV / 2
num_rays = W // 2
half_num_rays = num_rays // 2
delta_angle = FOV / num_rays
max_depth = 20

screen_dist = half_w / tan(half_FOV)
scale = W // num_rays

texture_size = 256
half_texture_size = texture_size / 2

#Font and stuff for ease of storage

font = 'coolfont.ttf' 
title_font = pygame.font.Font(font,50) #all of these are borrowed and slightly modified from the previous lab
title_font2 = pygame.font.Font(font,25) 
title_font3 = pygame.font.Font(font,35)
title_surface = title_font.render('Space Catman frog killer!',1,(255,255,255))
title_surface2 = title_font2.render('press space to continue',1,(255,255,255))
title_surface3 = title_font3.render('You died you poor little troglodyte',1,(255,255,255))
title_surface4 = title_font2.render('Press space to close the game',1,(255,255,255))
title_surface5 = title_font3.render('You won you beautiful little Hobgoblin!!',1,(255,255,255))
title_surface6 = title_font2.render('Im so proud!! :) press space to exit',1,(255,255,255))
title_rect = title_surface.get_rect()
title_rect.center = (W/2,H/2-55)
title_rect2 = title_surface2.get_rect()
title_rect2.center = (W/2,H/2)
title_rect5 = title_surface5.get_rect()
title_rect5.center = (W/2,H/2-55)