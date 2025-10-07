import sys
import pygame as pg
from pygame.locals import *
from Army import *
from Spawn import *
from Soldier import *
from LogicInLoop import *


fpsclock = pg.time.Clock()
fps = 60
selected_center = None
soliders = []
defenders = []
SpawnDef(defenders)
selected_unit = None   

while True:
    SpawnMap(display)
    SpawnWall(display)
    SpawnStone(display)
    SpawnDoor(display)
    DrawDef(display, defenders, soliders)

    for i in soliders:
        i.Move(display, MARGIN_X, MARGIN_Y, CELL_W, CELL_H)

    for event in pg.event.get():
        if event.type == QUIT:
            pg.quit()
            sys.exit()
        elif event.type == KEYDOWN:
            if event.key == pg.K_1:
                selected_unit = "wizard"
            elif event.key == pg.K_2:
                selected_unit = "golem"
            elif event.key == pg.K_3:
                selected_unit = "scout"
            elif event.key == pg.K_4:
                selected_unit = "crazy"
            else:
                selected_unit = None
        elif event.type == MOUSEBUTTONDOWN and event.button == 1:
            mx, my = pg.mouse.get_pos()
            if MARGIN_X <= mx < MARGIN_X + MAP_W and MARGIN_Y <= my < MARGIN_Y + MAP_H:
                col = (mx - MARGIN_X) // CELL_W
                row = (my - MARGIN_Y) // CELL_H
                selected_center = (col * CELL_W + CELL_W // 2,
                                row * CELL_H + CELL_H // 2)
                print(f"Click tại ô ({row}, {col}), tâm pixel = {selected_center}")
                if (row >= 0 and (col < 2 or col > 17)) or (col >= 0 and (row < 2 or row > 17)): 
                    if selected_unit == "wizard":
                        new_soldier = SpawnWizard((row, col))
                        soliders.append(new_soldier)
                    elif selected_unit == "golem":
                        new_soldier = SpawnGolem((row, col))
                        soliders.append(new_soldier)
                    elif selected_unit == "scout":
                        new_soldier = SpawnScout((row, col))
                        soliders.append(new_soldier)
                    elif selected_unit == "crazy":
                        new_soldier = SpawnCrazy((row, col))
                        soliders.append(new_soldier)

    pg.display.update()
    fpsclock.tick(fps)

