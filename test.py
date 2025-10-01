import sys
import pygame as pg
from pygame.locals import *
from Army import *
import random
from Spawn import *
from Soldier import *

fpsclock = pg.time.Clock()
fps = 60
selected_center = None
soliders = []
selected_unit = None   # biến lưu loại lính đang chọn
def pixel_to_cell(px, py, offset_x, offset_y, cell_w, cell_h):
    col = int((px - offset_x) // cell_w)
    row = int((py - offset_y) // cell_h)
    return (row, col)
while True:
    SpawnMap(display)
    SpawnWall(display)
    SpawnDef(display)
    SpawnStone(display)
    SpawnDoor(display)
    
    # update & draw lính
    for s in soliders:
        cell_pos = pixel_to_cell(
                s.pixel_pos[0], s.pixel_pos[1],
                MARGIN_X, MARGIN_Y, CELL_W, CELL_H
            )
        print(s.hp)
        s.Move(display, MARGIN_X, MARGIN_Y, CELL_W, CELL_H)
        # Nếu lính tới đích thì attack
        if len(s.path) == s.target_index:
            s.Attack(display, s.pixel_pos, CELL_W, CELL_H)
        # Nếu máu <= 0 thì chết
        if s.hp <= 0:
            s.Die(display, s.pixel_pos, CELL_W, CELL_H)
            if s.die:
                soliders.remove(s)
            continue
        current_time = pg.time.get_ticks()
        damage_interval = 200  # 1000 ms = 1 giây
        if current_time - s.last_damage_time >= damage_interval:
            # Chuyển pixel -> ô (row, col)
            if cell_pos in dangerdef1:
                s.hp -= max(0, (100 - s.armor))
                s.last_damage_time = current_time
            elif cell_pos in dangerdef2:
                s.hp -= max(0, (200 - s.armor))
                s.last_damage_time = current_time
            elif cell_pos in dangerdef3:
                s.hp -= max(0, (300 - s.armor))
                s.last_damage_time = current_time
        

    for event in pg.event.get():
        if event.type == QUIT:
            pg.quit()
            sys.exit()
        # --- Chọn loại lính bằng phím số ---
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
        # --- Spawn lính bằng chuột trái ---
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

