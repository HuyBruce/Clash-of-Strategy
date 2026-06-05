from Army import *
from ValueSetting import *
import pygame as pg
from DefendType import *



def SpawnMap(display):
    display.fill((23, 27, 33))

    map_shadow = pg.Rect(MARGIN_X, MARGIN_Y, MAP_W, MAP_H).inflate(24, 24)
    pg.draw.rect(display, (0, 0, 0), map_shadow.move(0, 8), border_radius=12)
    pg.draw.rect(display, (42, 48, 56), map_shadow, border_radius=12)

    display.blit(grid_surface, (MARGIN_X, MARGIN_Y))

    pg.draw.rect(display, (16, 18, 22), (MARGIN_X, MARGIN_Y, MAP_W, MAP_H), 2)

    for i in range(ROWS):
        for j in range(COLS):
                draw_tile(display, tile1, i, j)

def SpawnWall(display):
    for i in block:
        if i not in vertical:
            if i not in nowall:
                draw_tile(display, tile2, i[0], i[1])
    for i in vertical:
        if i not in nowall:
            draw_tile(display, tile3, i[0], i[1])
    for i in onLeft:
        draw_tile(display, tile4, i[0], i[1])
    
    for i in onRight:
        draw_tile(display, tile5, i[0], i[1])
   
    for i in downLeft:
        draw_tile(display, tile6, i[0], i[1])

    for i in downRight:
        draw_tile(display, tile7, i[0], i[1])

def SpawnDef1( defenders):
    for i in defender1:
        defend = DefNor(i, bullet_folder="img/Bullet1")
        defend.SetImages(tileDef1Up, tileDef1Down)
        defend.LoadAtkArea(i, 3)
        defenders.append(defend)

def SpawnDef2(defenders):
    for i in defender2:
        defend = DefEvil(i, bullet_folder="img/Bullet1")
        defend.SetImages(tileDef2Up, tileDef2Down)
        defend.LoadAtkArea(i, 4)
        defenders.append(defend)

def SpawnDef3(defenders):
    for i in defender3:
        defend = DefKing(i, bullet_folder="img/Bullet1")
        defend.SetImages(tileDef3Up, tileDef3Down)
        defend.LoadAtkArea(i, 5)
        defenders.append(defend)

def SpawnDef(defenders):
    SpawnDef1(defenders)
    SpawnDef2(defenders)
    SpawnDef3( defenders)

def SpawnStone(display):
    for i in stone:
        draw_tile(display, tile9, i[0], i[1])


def _unit_size(multiplier):
    size = max(44, int(CELL_W * multiplier))
    return (size, size)


def SpawnCrazy(position):
    row, col = position

    soldier = Crazy()
    soldier.GetFrames("move", "img/Crazy/Move", 19, _unit_size(1.8))
    soldier.GetFrames("attack", "img/Crazy/Attack", 26, _unit_size(1.8))
    soldier.GetFrames("die", "img/Crazy/Dead", 24, _unit_size(1.8))
    targets = []
    if defender1:
        targets += defender1
    if defender2:
        targets += defender2
    if defender3:
        targets += defender3

    if targets:
        path = soldier.FindWay(row, col, targets, block)   
    else:
        path = []

    soldier.SetPath(path, MARGIN_X, MARGIN_Y, CELL_W, CELL_H)
    return soldier
def SpawnGolem(position):
    row, col = position

    soldier = Commander()
    soldier.GetFrames("move", "img/GolemAsao/Move", 29, _unit_size(2.1))
    soldier.GetFrames("attack", "img/GolemAsao/Attack", 26, _unit_size(2.1))
    soldier.GetFrames("die", "img/GolemAsao/Dead", 26, _unit_size(2.1))

    targets = []
    if defender1:
        targets += defender1
    if defender2:
        targets += defender2
    if defender3:
        targets += defender3

    if targets:
        path = soldier.FindWay(row, col, targets, block)  
    else:
        path = []

    soldier.SetPath(path, MARGIN_X, MARGIN_Y, CELL_W, CELL_H)
    return soldier
def SpawnScout(position):
    row, col = position

    soldier = Scout()
    soldier.GetFrames("move", "img/Scout/Move", 20, _unit_size(1.9))
    soldier.GetFrames("attack", "img/Scout/Attack", 6, _unit_size(1.9))
    soldier.GetFrames("die", "img/Scout/Dead", 19, _unit_size(1.9))

    targets = []
    if defender1:
        targets += defender1
    if defender2:
        targets += defender2
    if defender3:
        targets += defender3

    if targets:
        path = soldier.FindWay(row, col, targets, block)  
    else:
        path = []

    soldier.SetPath(path, MARGIN_X, MARGIN_Y, CELL_W, CELL_H)
    return soldier
def SpawnWizard(position):
    row, col = position

    soldier = Infantry()
    soldier.GetFrames("move", "img/Wizard/Move", 8, _unit_size(2.4),)
    soldier.GetFrames("attack", "img/Wizard/Attack", 8, _unit_size(2.4))
    soldier.GetFrames("die", "img/Wizard/Dead", 7, _unit_size(1.9),)

    targets = []
    if defender1:
        targets += defender1
    if defender2:
        targets += defender2
    if defender3:
        targets += defender3

    if targets:
        path = soldier.FindWay(row, col, targets, block)
    else:
        path = []

    soldier.SetPath(path, MARGIN_X, MARGIN_Y, CELL_W, CELL_H)
    return soldier
