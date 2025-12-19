import pygame
import random
from pygame.locals import *
import sys
import os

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

#images
EggsyIdle1 = pygame.image.load("C:\games\egggame\EggIdle.png").convert_alpha()
EggsyIdle2 = pygame.image.load("C:\games\egggame\EggIdle2.png").convert_alpha()
EggsyWalk1 = pygame.image.load("C:\games\egggame\EggWalk1.png").convert_alpha()   
EggsyWalk2 = pygame.image.load("C:\games\egggame\EggWalk2.png").convert_alpha()   

#Eggsy = pygame.transform.smoothscale(Eggsysml, (200,400))


#AnimationArrays
IdleEggsy = [EggsyIdle1,EggsyIdle2]


#Vars
currentspriteEggsyIdle = 0
EggsyAnimationTimer = 0
playerState = "Idle"


#Classes

#Eggsy
players = []
class Player:
    def __init__(self, color, x, y, xsize, ysize, state, speed):
        self.color = color
        self.x = x
        self.y = y
        self.xsize = xsize
        self.ysize = ysize
        self.state = state
        self.speed = speed
    
    def draw(self):
        self.rect=pygame.draw.rect(win, self.color, (self.x, self.y ,self.xsize, self.ysize))

    def move(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_RIGHT]:
            playerState = "WalkRight"
            self.x += self.speed
        elif keys[pygame.K_LEFT]:
            playerState = "WalkLeft"
            self.x -= self.speed
            
    def state(self):
        pass
    
    def animate(self):
        global currentspriteEggsyIdle
        global EggsyAnimationTimer
        if playerState == "Idle":
            win.blit(IdleEggsy[currentspriteEggsyIdle], ((eggsy.x-2),(eggsy.y-5)))
            EggsyAnimationTimer += 1
            if EggsyAnimationTimer == 30:
                currentspriteEggsyIdle+=1
                if currentspriteEggsyIdle > (len(IdleEggsy)-1):
                    currentspriteEggsyIdle = 0
                EggsyAnimationTimer = 0
    
    def change(self):
        pass

eggsy = Player(white, 20,20,60,100,"Idle",5)

#funcs



#main loop
run = True
while run:

    pygame.time.delay(10)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

    eggsy.draw()    
    eggsy.animate()
    eggsy.move()

    
    pygame.display.update()
    clock.tick(60)
    win.fill(white)
pygame.quit()
os.system('cls')
sys.exit()
