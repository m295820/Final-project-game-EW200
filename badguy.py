from sprites import *
from random import randint, random, choice
from math import sin, cos, atan2
pygame.mixer.init()
ow = pygame.mixer.Sound('pain.mp3')
dead = pygame.mixer.Sound('lego.mp3')
pew = pygame.mixer.Sound('pew.mp3')

class NPC(Animated_sprites):
    def __init__(self, game, path='badguy/0.png', pos=(14.5, 1.5), scale=.6, shift=.38, animation_time=180):
        super().__init__(game, path, pos, scale, shift, animation_time)
        self.attack_images = self.get_images(self.path + '/attack')
        self.death_images = self.get_images(self.path + '/death')
        self.idle_images = self.get_images(self.path + '/idle')
        self.pain_images = self.get_images(self.path + '/pain')
        self.walk_images = self.get_images(self.path + '/walk')
        
        self.attack_dist = randint(2,5)
        self.speed = .02
        self.size = 10
        self.health = 100
        self.attack_damage = 10
        self.accuracy = .15
        self.alive = 1
        self.pain = 0
        self.player_search = 0
        
        self.ray_cast_value = 0
        self.frame_counter = 0
        
        
    def update(self):
        self.check_animation_time()
        self.get_sprite()
        self.run_logic()
        
    def check_wall(self, x, y):
        return (x, y) not in self.game.map.world_map
    
    def check_wall_collision(self, dx, dy):
        if self.check_wall(int(self.x + dx*self.size), int(self.y)):
            self.x += dx
        if self.check_wall(int(self.x), int(self.y + dy*self.size)):
            self.y += dy
    
    def movement(self):
        next_pos = self.game.pathfinding.get_path(self.map_pos, self.game.player.map_pos)
        next_x, next_y = next_pos
        
        if next_pos not in self.game.object_handler.npc_positions:
            angle = atan2(next_y + .5 - self.y, next_x + .5 - self.x)
            dx = cos(angle) * self.speed
            dy = sin(angle) * self.speed
            self.check_wall_collision(dx, dy)
        
    def attack(self):
        if self.animation_trigger:
            pew.play()
            if random() < self.accuracy:
                self.game.player.get_damage(self.attack_damage)
            
        
    def animate_pain(self):
        self.animate(self.pain_images)
        if self.animation_trigger:
            self.pain = 0
            
    def animate_death(self):
        if not self.alive:
            if self.animation_trigger and self.frame_counter < len(self.death_images) - 1:
                self.death_images.rotate(-1)
                self.image = self.death_images[0]
                self.frame_counter += 1
        
    def check_hit_npc(self):
        if self.ray_cast_value and self.game.player.shot:
            if half_w - self.sprite_half_width <self.screen_x < half_w + self.sprite_half_width:
                ow.play()
                self.game.player.shot = 0
                self.pain = 1
                self.health -= self.game.weapon.damage
                self.check_health()
                
    def check_health(self):
        if self.health < 1:
            self.alive = 0
            dead.play()
            
        
    def run_logic(self):# ****inspired****
        if self.alive:
            self.ray_cast_value = self.ray_cast_player_npc()
            self.check_hit_npc()
            if self.pain:
                self.animate_pain()
                
            elif self.ray_cast_value:
                self.player_search = 1
                if self.dist < self.attack_dist:
                    self.animate(self.attack_images)
                    self.attack()
                else:
                    self.animate(self.walk_images)
                    self.movement()
                    
            elif self.player_search:
                self.animate(self.walk_images)
                self.movement()
            else:
                self.animate(self.idle_images)
        else:
            self.animate_death()
                
    @property
    def map_pos(self):
        return int(self.x), int(self.y)
    
    def ray_cast_player_npc(self):
        if self.game.player.map_pos == self.map_pos: #this is copied almost entirely from the raycasting folder
            return 1
        
        wall_dist_v, wall_dist_h = 0, 0
        player_dist_v, player_dist_h = 0, 0
        
        ox, oy = self.game.player.pos
        x_map, y_map = self.game.player.map_pos
        
        texture_vert, texture_hor = 1, 1
        
        ray_angle = self.theta
        sin_a = sin(ray_angle)
        cos_a = cos(ray_angle)
        
        #horizontals
        y_hor, dy = (y_map + 1, 1) if sin_a > 0 else (y_map - 1e-6, -1)
        
        depth_hor = (y_hor - oy) / sin_a
        x_hor = ox + depth_hor * cos_a
        
        delta_depth = dy / sin_a
        dx = delta_depth * cos_a
        
        for i in range(max_depth):
            tile_hor = int(x_hor), int(y_hor)
            if tile_hor == self.map_pos:
                player_dist_h = depth_hor
                break
            if tile_hor in self.game.map.world_map:
                wall_dist_h = depth_hor
                break
            x_hor += dx
            y_hor += dy
            depth_hor += delta_depth
        
        #verticles
        x_vert, dx = (x_map + 1, 1) if cos_a > 0 else (x_map - 1e-6, -1)
        
        depth_vert = (x_vert - ox) / cos_a
        y_vert = oy + depth_vert *sin_a
        
        delta_depth = dx / cos_a
        dy = delta_depth*sin_a
        
        for i in range (max_depth):
            tile_vert = int(x_vert), int(y_vert)
            if tile_vert == self.map_pos:
                player_dist_v = depth_vert
                break
            if tile_vert in self.game.map.world_map:
                wall_dist_v = depth_vert
                break
            x_vert += dx
            y_vert += dy
            depth_vert += delta_depth
        
        player_dist = max(player_dist_v, player_dist_h)
        wall_dist = max(wall_dist_v, wall_dist_h)
    
        if 0 < player_dist < wall_dist or not wall_dist:
            return 1
        return 0
    
#     def draw_ray_cast(self):
#         pass

    
