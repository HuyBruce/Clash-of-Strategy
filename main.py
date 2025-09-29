import sys
import pygame as pg
from pygame.locals import *

pg.init()

White = (255,255,255)

display = pg.display.set_mode((1500, 1000))
pg.display.set_caption("Clash of Clans shopee")

fpsclock = pg.time.Clock()
fps = 300

while True:
    display.fill(White)

    for event in pg.event.get():
        if event.type == QUIT:
            pg.quit()
            sys.exit()

    

    pg.display.update()
    fpsclock.tick(fps)