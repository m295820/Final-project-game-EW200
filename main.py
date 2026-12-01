import pygame
import sys
from settings import *
from map import *
from player import *
from raycasting import *
from object_renderer import *
from sprites import *
from object_handler import *
from weapon import *
from pathfinding import *

#All sections of code that were inspired by a turtorial are marked with ****inspired**** the specific turtorial is linked

class Game: # this is the main game engine that all other functions/methods are called from ****inspired****
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode(RES)
        self.clock = pygame.time.Clock()
        self.delta_time = 1
        self.new_game()
        
    def new_game(self): #this is where all the options are called
        self.map = Map(self)
        self.player = Player(self)
        self.object_renderer = Objectrenderer(self)
        self.raycasting = Raycasting(self)
        self.object_handler = Objecthandler(self)
        self.weapon = Weapon(self)
        self.pathfinding = Pathfinding(self)
    
    def update(self):
        self.player.update()
        self.raycasting.update()
        self.object_handler.update()
        self.weapon.update()
        pygame.display.flip()
        self.delta_time = self.clock.tick(FPS)
        pygame.display.set_caption(f'{self.clock.get_fps() :.1f}')# this just displays the fps in the caption of the game
        
    def draw(self):
        self.object_renderer.draw()
        self.weapon.draw()
#         self.map.draw() #these are a neat way to observe how the game works on a two dimensional level
#         self.player.draw()
        
    def check_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE): #this just allows you to exit the game by closing the window or
                pygame.quit()																				 # by pressing excape
                sys.exit() #this allows the program to close without giving an error
            self.player.single_fire_event(event) # this just checks if you have shot
        
    def run(self):
        while not self.player.dead and not self.object_handler.victory: #as long as the player is not dead this loop will continue and 
            self.check_events()
            self.update()
            self.draw()
            
# if __name__ == '__main__':
#     game = Game()
#     game.run()

screen = pygame.display.set_mode((W,H))
bg = pygame.Surface((W,H))
bg.fill((20,200,70))
running = 1
while running:
    events = pygame.event.get() #this is just the typical default screen that I borowed from the previous lab
    screen.blit(bg,(0,0))
    screen.blit(title_surface, title_rect)
    screen.blit(title_surface2, title_rect2)
    pygame.display.flip()
    for e in events:
        if e.type == pygame.QUIT:
            running = 0
            pygame.quit()
        if e.type == pygame.KEYDOWN:
            if e.key == pygame.K_SPACE:
                running = 0

running = 1
while running:
    game = Game()
    game.run()
    if game.player.dead or game.object_handler.victory:
        running = 0
        break
if game.object_handler.victory:
    run = 1
else:
    run = 0
while run:
    events = pygame.event.get()
    bg.fill((20,200,70))
    screen.blit(bg,(0,0))
    screen.blit(title_surface5, title_rect5)
    screen.blit(title_surface6, title_rect2) #this end part is almost the same as the previous lab
    pygame.display.flip()
    for e in events:
        if e.type == pygame.QUIT:
            run = 0
            pygame.quit()
        if e.type == pygame.KEYDOWN:
            if e.key == pygame.K_ESCAPE:
                run = 0
bg.fill((200,20,20))
run = 1
while run:
    if game.object_handler.victory:
        break
    events = pygame.event.get()
    screen.blit(bg,(0,0))
    screen.blit(title_surface3, title_rect5)
    screen.blit(title_surface4, title_rect2)
    pygame.display.flip()
    for e in events:
        if e.type == pygame.QUIT:
            run = 0
            pygame.quit()
        if e.type == pygame.KEYDOWN:
            if e.key == pygame.K_ESCAPE:
                run = 0
pygame.quit()
