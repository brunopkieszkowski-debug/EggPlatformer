import pygame
import random
from pygame.locals import *
import sys
import os
import Eggsy 
from Eggsy import *
import level1


#colors
back = (40,19,13)
black = (0,0,0)
white = (255,255,255)
blue = (0,0,255)

#win
clock = pygame.time.Clock()
winw, winh = 900, 700
win = pygame.display.set_mode((winw,winh))
pygame.display.set_caption("Eggsy")




#main loop
run = True
while run:

    pygame.time.delay(10)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
            
    global floor
    level1.drawtiles()
    Eggsy.functions()
#    print(level1.walls)       
#    print(Eggsy.eggsy.state)

    
    pygame.display.update()
    clock.tick(60)
    win.fill(white)
pygame.quit()
os.system('cls')
sys.exit()
