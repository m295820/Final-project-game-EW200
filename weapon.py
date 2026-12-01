from sprites import *

class Weapon(Animated_sprites): #almost everything outside of the walls themselves are just modifications to the animmated sprite class
    def __init__(self, game, path='gun/0.png', scale=.2, animation_time=90):
        super().__init__(game=game, path=path, scale=scale, animation_time=animation_time)
        self.images = deque([pygame.transform.smoothscale(img, (self.image.get_width()*scale, self.image.get_height()*scale))
        for img in self.images])
        self.weapon_pos = (half_w - self.images[0].get_width() // 2, H - self.images[0].get_height())
        self.reloading = 1
        self.num_images = len(self.images)
        self.frame_counter = 0
        self.damage = 25
        
    def animate_shot(self):
        if self.reloading:
            self.game.player.shot = 0
            if self.animation_trigger:
                self.images.rotate(-1)
                self.image = self.images[0]
                self.frame_counter += 1
                if self.frame_counter == self.num_images:
                    self.reloading = 0
                    self.frame_counter = 0
        
    def draw(self):
        self.game.screen.blit(self.images[0], self.weapon_pos)
        
    def update(self):
        self.check_animation_time()
        self.animate_shot()