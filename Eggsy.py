import pygame
import random
from pygame.locals import *
import sys
import os
import level1


winw,winh = 900,700
win = pygame.display.set_mode((winw,winh))

#images
EggsyIdle1R = pygame.image.load("/home/brungas/progs/pys/EggGame/sprites/EggIdle.png").convert_alpha()
EggsyIdle2R = pygame.image.load("/home/brungas/progs/pys/EggGame/sprites/EggIdle2.png").convert_alpha()
EggsyWalk1R = pygame.image.load("/home/brungas/progs/pys/EggGame/sprites/EggWalk1.png").convert_alpha()   
EggsyWalk2R = pygame.image.load("/home/brungas/progs/pys/EggGame/sprites/EggWalk2.png").convert_alpha()   
EggsyIdle1L = pygame.transform.flip(EggsyIdle1R, True, False)
EggsyIdle2L = pygame.transform.flip(EggsyIdle2R, True, False)
EggsyWalk1L = pygame.transform.flip(EggsyWalk1R, True, False)
EggsyWalk2L = pygame.transform.flip(EggsyWalk2R, True, False)

#AnimationArrays
IdleEggsyR = [EggsyIdle1R,EggsyIdle2R]
IdleEggsyL = [EggsyIdle1L,EggsyIdle2L]
EggsyWalkR=[EggsyWalk1R,EggsyWalk2R]
EggsyWalkL=[EggsyWalk1L,EggsyWalk2L]


#colors
white = (255,255,255)
Blue = (0,0,255)

#Vars
currentspriteEggsyIdle = 0
EggsyAnimationTimer = 0
EggsyWalkAnimTimer = 0
currentspriteEggsyWalkR = 0
currentspriteEggsyWalkL = 0
EggsyJumpAnimTimer=0
FloorCheck = False
Gravity = 1



#Eggsy
players = []
class Player:
    def __init__(self, color, x, y, xsize, ysize, state, speed, lastdir):
        self.color = color
        self.x = x
        self.y = y
        self.xsize = xsize
        self.ysize = ysize
        self.state = state
        self.speed = speed
        self.lastdir = "Right"
    
    def draw(self):
        self.rect=pygame.draw.rect(win, self.color, (self.x, self.y ,self.xsize, self.ysize))

    def move(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_RIGHT]:
            self.state = "WalkRight"
            self.x += self.speed
            self.lastdir = "Right"
            
        elif keys[pygame.K_LEFT]:
            self.state = "WalkLeft"
            self.x -= self.speed
            self.lastdir = "Left"

        elif keys[pygame.K_SPACE]:
            self.state = "Jump"

        if not any(keys) and self.lastdir == "Right" and self.state != "Jump":
            self.state = "IdleRight"
        if not any(keys) and self.lastdir == "Left" and self.state != "Jump":
            self.state = "IdleLeft"


    def jump(self):
        pass
            

    def gravity(self):
        if FloorCheck == False:
            self.y += Gravity
        else:
            self.y += 0   

    def collisions(self):
        global FloorCheck
        FloorCheck = False
        for wall in level1.walls:
            if self.rect.colliderect(wall):
                FloorCheck = True
                print(FloorCheck)                
                       
    def state(self):
        pass

    #All Animations (Working on Simplifying)
    def animate(self):
        global currentspriteEggsyIdle
        global EggsyAnimationTimer
        global EggsyWalkAnimTimer
        global currentspriteEggsyWalkR
        global currentspriteEggsyWalkL
        
        if self.state == "IdleRight":
            win.blit(IdleEggsyR[currentspriteEggsyIdle], ((eggsy.x-2),(eggsy.y-5)))
            EggsyAnimationTimer += 1
            if EggsyAnimationTimer == 25:
                currentspriteEggsyIdle+=1
                if currentspriteEggsyIdle > (len(IdleEggsyR)-1):
                    currentspriteEggsyIdle = 0
                EggsyAnimationTimer = 0
        elif self.state == "IdleLeft":
            win.blit(IdleEggsyL[currentspriteEggsyIdle], ((eggsy.x-2),(eggsy.y-5)))
            EggsyAnimationTimer += 1
            if EggsyAnimationTimer == 25:
                currentspriteEggsyIdle+=1
                if currentspriteEggsyIdle > (len(IdleEggsyL)-1):
                    currentspriteEggsyIdle = 0
                EggsyAnimationTimer = 0
                
        elif self.state == "WalkRight":
            win.blit(EggsyWalkR[currentspriteEggsyWalkR], ((eggsy.x-2),(eggsy.y-5)))
            EggsyWalkAnimTimer += 1
            if EggsyWalkAnimTimer == 30:
                currentspriteEggsyWalkR+=1
                if currentspriteEggsyWalkR > (len(EggsyWalkR)-1):
                    currentspriteEggsyWalkR = 0
                EggsyWalkAnimTimer = 0
                
        elif self.state == "WalkLeft":
            win.blit(EggsyWalkL[currentspriteEggsyWalkL], ((eggsy.x-2),(eggsy.y-5)))
            EggsyWalkAnimTimer += 1
            if EggsyWalkAnimTimer == 30:
                currentspriteEggsyWalkL+=1
                if currentspriteEggsyWalkL > (len(EggsyWalkL)-1):
                    currentspriteEggsyWalkL = 0
                EggsyWalkAnimTimer = 0

        elif self.state == "Jump":
            win.blit(EggsyIdle1R,((eggsy.x-2),(eggsy.y-5)))
                                
    #Break to yolk        
    def change(self):
        pass


#functions 
#This is so that I can call it in one line in Main
def functions():
    eggsy.draw()
    eggsy.animate()
    eggsy.move()
    #eggsy.jump()
    eggsy.gravity()
    #eggsy.collisions()


eggsy = Player(white, 100,100,60,100,"IdleRight",4,"Right")
