import pygame
from math import sin, cos
from settings import *

class Raycasting: #****inspired**** really big inspired, this is esentially the entire game engine that takes 2d grids and converts it
    def __init__(self, game): # into a 3d wall projection
        self.game = game
        self.ray_casting_result = []
        self.objects_to_render = []
        self.textures = self.game.object_renderer.wall_textures
        
    def get_objects_to_render(self):
        self.objects_to_render = []
        for ray, values in enumerate(self.ray_casting_result):
            depth, proj_height, texture, offset = values
            
            if proj_height < H: #this ensures that it doesnt try to make the wall larger than the screen and tank performance
                wall_column = self.textures[texture].subsurface(offset*(texture_size - scale), 0, scale, texture_size)
                wall_column = pygame.transform.scale(wall_column,(scale, proj_height))
                wall_pos = (ray*scale, half_h - proj_height//2)
            else:
                texture_height = texture_size*H / proj_height
                wall_column = self.textures[texture].subsurface(
                    offset*(texture_size - scale), half_texture_size - texture_height // 2, scale, texture_height
                )
                wall_column = pygame.transform.scale(wall_column, (scale, H))
                wall_pos = (ray*scale, 0)
            
            self.objects_to_render.append((depth, wall_column, wall_pos))
        
    def ray_cast(self): #this is the ray casting method the source of terrible drama
        self.ray_casting_result = [] 
        ox, oy = self.game.player.pos #this is just the players location
        x_map, y_map = self.game.player.map_pos #this is the players grid
        
        texture_vert, texture_hor = 1, 1
        
        ray_angle = self.game.player.angle - half_FOV + .0001
        for ray in range(num_rays):
            sin_a = sin(ray_angle)
            cos_a = cos(ray_angle)
            
            #horizontals this finds the horizontal collision of the ray on the 2d grid
            y_hor, dy = (y_map + 1, 1) if sin_a > 0 else (y_map - 1e-6, -1)
            
            depth_hor = (y_hor - oy) / sin_a
            x_hor = ox + depth_hor * cos_a
            
            delta_depth = dy / sin_a
            dx = delta_depth * cos_a
            
            for i in range(max_depth):
                tile_hor = int(x_hor), int(y_hor)
                if tile_hor in self.game.map.world_map:
                    texture_hor = self.game.map.world_map[tile_hor]
                    break
                x_hor += dx
                y_hor += dy
                depth_hor += delta_depth
            
            #verticles this finds the verticle collision of the ray on the 2d grid
            x_vert, dx = (x_map + 1, 1) if cos_a > 0 else (x_map - 1e-6, -1)
            
            depth_vert = (x_vert - ox) / cos_a
            y_vert = oy + depth_vert *sin_a
            
            delta_depth = dx / cos_a
            dy = delta_depth*sin_a
            
            for i in range (max_depth):
                tile_vert = int(x_vert), int(y_vert)
                if tile_vert in self.game.map.world_map:
                    texture_vert = self.game.map.world_map[tile_vert]
                    break
                x_vert += dx
                y_vert += dy
                depth_vert += delta_depth
                
            #depth, texture offset
            if depth_vert < depth_hor:
                depth, texture = depth_vert, texture_vert
                y_vert %= 1
                offset = y_vert if cos_a > 0 else (1 - y_vert)
            else:
                depth, texture = depth_hor, texture_hor
                x_hor %=1
                offset = (1 - x_hor) if sin_a > 0 else x_hor
                
            #remove fishbowl effect
            depth *= cos(self.game.player.angle - ray_angle)
            
            #projection
            proj_height = screen_dist / (depth + .0001)
            
            self.ray_casting_result.append((depth, proj_height, texture, offset))
            
            
            ray_angle += delta_angle
    
    def update(self):
        self.ray_cast()
        self.get_objects_to_render()
