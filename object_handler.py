from sprites import *
from badguy import *
from random import randint

class Objecthandler: #this just acts as a single place for all the different objects to be specified ****inspired****
    def __init__(self, game):
        self.game = game
        self.sprite_list = []
        self.npc_list = []
        self.npc_dead_list = []
        self.numbernpc = npcs
        self.kills_to_win = kills
        self.victory = 0
        
        self.npc_sprite_path = 'badguy'
        self.static_sprite_path = 'fireball1.png'
        self.anim_sprite_path = 'animatedtest'
        add_sprite = self.add_sprite
        add_npc = self.add_npc
        self.npc_positions = {}
        self.npc_spawnpoints = [(14.5,1.5),(14.5,14.5),(24.5,1.5),(20.5,14.5),(1.5,14.5)]
        #sprite map
#         add_sprite(Spriteobject(game))
        add_sprite(Animated_sprites(game))
        add_sprite(Animated_sprites(game, pos=(1.5, 1.5)))
        
        for i in range(self.numbernpc):
            add_npc(NPC(game, pos=self.npc_spawnpoints[randint(0,4)]))
        #npc map
#         add_npc(NPC(game))
#         add_npc(NPC(game, pos=(14.5,1.5)))
        
    def update(self):
        self.npc_positions = {npc.map_pos for npc in self.npc_list if npc.alive}
        [sprite.update() for sprite in self.sprite_list]
        [npc.update() for npc in self.npc_list]
        self.check_if_everyone_dead()
        
    def check_if_everyone_dead(self):
        cur_time = pygame.time.get_ticks()
        for npc in self.npc_list:
            if not npc.alive:
                if not hasattr(npc, 'death_time'): #this helps to assign a time of death to each npc so they are removed after 2 seconds
                    npc.death_time = cur_time
                    self.npc_dead_list.append(npc)
                    print('hello')
        self.npc_list = [npc for npc in self.npc_list if npc.alive or (cur_time - npc.death_time < 2000)]
        if len(self.npc_dead_list) > self.kills_to_win:
            self.victory = 1
            #print(self.victory)
            
                
        
    def add_npc(self, npc):
        self.npc_list.append(npc)
        
    def add_sprite(self, sprite):
        self.sprite_list.append(sprite)