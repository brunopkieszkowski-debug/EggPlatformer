import pygame 
import sys
import os
from pygame.locals import *


winw,winh = 900,700
win = pygame.display.set_mode((winw,winh))


Blue = (0,0,255)
#images
FloorTile = pygame.image.load("/home/brungas/progs/pys/EggGame/tiles/Tile1.png")
WallTile = pygame.image.load("/home/brungas/progs/pys/EggGame/tiles/Tile2.png").convert_alpha

#TileNumbers

tileset = [
['1','1','1','1','1','1','1','1','1','1','1','1','1','1'],
['1','0','0','0','0','0','0','0','0','0','0','0','0','1'],
['1','0','0','0','0','0','0','0','0','0','0','0','0','1'],
['1','0','0','0','0','0','0','0','0','0','0','0','0','1'],
['1','0','0','0','0','0','0','0','0','0','0','0','0','1'],
['1','1','1','1','1','0','0','0','0','0','0','0','0','1'],
['1','0','0','0','0','0','0','0','0','0','0','0','0','1'],
['1','0','0','0','0','0','0','0','0','0','0','0','0','1'],
['1','0','0','0','0','0','0','0','0','0','0','0','0','1'],
['1','0','0','0','0','0','0','0','0','0','0','0','0','1'],
['1','1','1','1','1','1','1','1','1','1','1','1','1','1']
]

#floor = pygame.Rect(x*64, y*64, 64, 64)

walls = []

def drawtiles():
    y = 0
    for row in tileset:
        x = 0
        for tile in row:
            if tile == "1":
                #win.blit(FloorTile,(x*64,y*64))
                floor = pygame.Rect(x*64, y*64, 64, 64)
                pygame.draw.rect(win, Blue, floor)
                walls.append(floor)
                win.blit(FloorTile,(x*64,y*64))
            x += 1
        y += 1            
