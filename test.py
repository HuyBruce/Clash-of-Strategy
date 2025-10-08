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
selected_unit = None   

last_spawn_time = 0
spawn_cooldown = 500
last_unit_type = None

message = ""
message_time = 0
message_duration = 2000

gold = 1000
font = pg.font.SysFont("consolas", 24, bold=True)
while True:
    SpawnMap(display)
    SpawnWall(display)
    SpawnStone(display)
    DrawDef(display, defenders, soliders)
    for i in soliders[:]:
        if i.die:
            soliders.remove(i)
            continue

        i.Move(display, MARGIN_X, MARGIN_Y, CELL_W, CELL_H)

        if i.hp <= 0:
            i.Die(display, i.pixel_pos, CELL_W, CELL_H)
            continue
        if len(i.path) - 1 == i.target_index:
            for j in defenders[:]:
                if j.pos == i.path[len(i.path) - 1]:
                    i.Attack(display, i.pixel_pos, CELL_W, CELL_H, j)
                    if j.hp <= 0:
                        # --- Trụ bị phá ---
                        j.Die()  # xóa khỏi defender1/2/3
                        defenders.remove(j)
                        gold += 2500

                        # --- Lính replan tới trụ mới ---
                        from ValueSetting import defender1, defender2, defender3, block, MARGIN_X, MARGIN_Y, CELL_W, CELL_H
                        targets = []
                        if defender1:
                            targets += defender1
                        if defender2:
                            targets += defender2
                        if defender3:
                            targets += defender3

                        if targets:
                            row, col = i.GetCell(CELL_W, CELL_H, MARGIN_X, MARGIN_Y)
                            new_path = i.FindWay(row, col, targets, block)
                            if new_path:
                                i.SetPath(new_path, MARGIN_X, MARGIN_Y, CELL_W, CELL_H)
                                i.SetState("move")
                        else:
                            i.SetState("idle")

                        break

        if i.path[len(i.path) - 1] not in targets:
            pos = i.GetCell(CELL_W, CELL_H, MARGIN_X, MARGIN_Y)
            i.Die(display, pos, CELL_W, CELL_H)

    DrawStats(display, stats)
    gold_text = font.render(f"Gold: {gold}", True, (255, 215, 0))
    gold_rect = gold_text.get_rect(topright=(display.get_width() - 20, 10))
    pg.draw.rect(display, (50, 50, 50), gold_rect.inflate(20, 10))
    display.blit(gold_text, gold_rect)
    if message and pg.time.get_ticks() - message_time < message_duration:
        msg_text = font.render(message, True, (255, 100, 100))
        msg_rect = msg_text.get_rect(center=(display.get_width() // 2, 50))
        pg.draw.rect(display, (0, 0, 0), msg_rect.inflate(20, 10))
        display.blit(msg_text, msg_rect)
    if len(defenders) <= 0:
        victory_text = font.render(" Victory! All towers destroyed!", True, (255, 255, 0))
        victory_rect = victory_text.get_rect(center=(display.get_width() // 2, display.get_height() // 2))
        pg.draw.rect(display, (0, 0, 0), victory_rect.inflate(40, 20))
        display.blit(victory_text, victory_rect)
        pg.display.update()
        pg.time.wait(3000)
        pg.quit()
        sys.exit()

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
                    current_time = pg.time.get_ticks()
                    if selected_unit == "wizard":
                        if gold - 150 < 0:
                            message = "Not enough gold!"
                            message_time = current_time
                            continue
                    elif selected_unit == "golem":
                        if gold - 300 < 0:
                            message = "Not enough gold!"
                            message_time = current_time
                            continue
                    elif selected_unit == "scout":
                        if gold - 200 < 0:
                            message = "Not enough gold!"
                            message_time = current_time
                            continue
                    elif selected_unit == "crazy":
                        if gold - 120 < 0:
                            message = "Not enough gold!"
                            message_time = current_time
                            continue
                    if current_time - last_spawn_time < spawn_cooldown:
                        remain = (spawn_cooldown - (current_time - last_spawn_time)) / 1000
                        message = f"Please wait {remain:.1f}s before spawning!"
                        message_time = current_time
                        continue
                    if selected_unit is None and last_unit_type is not None:
                        selected_unit = last_unit_type
                    if selected_unit is None:
                        continue
                    if selected_unit == "wizard":
                        new_soldier = SpawnWizard((row, col))
                    elif selected_unit == "golem":
                        new_soldier = SpawnGolem((row, col))
                    elif selected_unit == "scout":
                        new_soldier = SpawnScout((row, col))
                    elif selected_unit == "crazy":
                        new_soldier = SpawnCrazy((row, col))
                    else:
                        continue
                    gold -= new_soldier.price
                    soliders.append(new_soldier)
                    stats[selected_unit]["deployed"] += 1
                    message = ""
                    last_spawn_time = current_time
                    last_unit_type = selected_unit
    pg.display.update()
    fpsclock.tick(fps)

