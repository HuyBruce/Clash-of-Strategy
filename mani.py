import sys
import pygame as pg
from pygame.locals import *


pg.init()

display = pg.display.set_mode((500,400))
pg.display.set_caption("A star find way to goal")
while True:
    for event in pg.event.get():
        if event.type == QUIT:
            pg.quit()
            sys.exit()
    pg.display.update()

