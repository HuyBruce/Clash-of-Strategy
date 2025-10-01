from Army import *
from ValueSetting import *
import pygame as pg


def grid_to_pixel(row, col):
    x = col * CELL_W + CELL_W // 2 + MARGIN_X
    y = row * CELL_H + CELL_H // 2 + MARGIN_Y
    return (x, y)

def draw_tile(display, tile, row, col):
    center_x, center_y = grid_to_pixel(row, col)
    rect = tile.get_rect(center=(center_x, center_y))
    display.blit(tile, rect)

def SpawnMap(display):
    display.fill((255,255,255))

    display.blit(grid_surface, (MARGIN_X, MARGIN_Y))

    pg.draw.rect(display, (0, 0 ,0), (MARGIN_X, MARGIN_Y, MAP_W, MAP_H), 2)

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

def SpawnDef1(display):
    for i in defender1:
        draw_tile(display, tileDef1Down, i[0], i[1])
        draw_tile(display, tileDef1Up, i[0] - 1, i[1])

def SpawnDef2(display):
    for i in defender2:
        draw_tile(display, tileDef2Down, i[0], i[1])
        draw_tile(display, tileDef2Up, i[0] - 1, i[1])

def SpawnDef3(display):
    for i in defender3:
        draw_tile(display, tileDef3Down, i[0], i[1])
        draw_tile(display, tileDef3Up, i[0] - 1, i[1])

def SpawnDef(display):
    SpawnDef1(display)
    SpawnDef2(display)
    SpawnDef3(display)

def SpawnStone(display):
    for i in stone:
        draw_tile(display, tile9, i[0], i[1])

def SpawnDoor(display):
    for i in door:
        draw_tile(display, tile11, i[0], i[1])

def SpawnCrazy(position):
    # position là (row, col) theo quy ước trên
    row, col = position

    soldier = Crazy()
    soldier.GetFrames("move", "img/Crazy/Move", 19, (90, 90))
    soldier.GetFrames("attack", "img/Crazy/Attack", 26, (90, 90))
    soldier.GetFrames("die", "img/Crazy/Dead", 24, (90, 90))

    # gom toàn bộ target list (mỗi target là (row, col))
    targets = []
    if defender1:
        targets += defender1
    if defender2:
        targets += defender2
    if defender3:
        targets += defender3

    if targets:
        path = soldier.FindWay(row, col, targets, block)   # LƯU Ý: truyền (row,col) là start
    else:
        path = []

    soldier.SetPath(path, MARGIN_X, MARGIN_Y, CELL_W, CELL_H)
    return soldier
def SpawnGolem(position):
    row, col = position

    soldier = Commander()
    soldier.GetFrames("move", "img/GolemAsao/Move", 29, (100, 100))
    soldier.GetFrames("attack", "img/GolemAsao/Attack", 26, (100, 100))
    soldier.GetFrames("die", "img/GolemAsao/Dead", 26, (100, 100))

    # gom toàn bộ target list (mỗi target là (row, col))
    targets = []
    if defender1:
        targets += defender1
    if defender2:
        targets += defender2
    if defender3:
        targets += defender3

    if targets:
        path = soldier.FindWay(row, col, targets, block)   # LƯU Ý: truyền (row,col) là start
    else:
        path = []

    soldier.SetPath(path, MARGIN_X, MARGIN_Y, CELL_W, CELL_H)
    return soldier
def SpawnScout(position):
    row, col = position

    soldier = Scout()
    soldier.GetFrames("move", "img/Scout/Move", 20, (100, 100))
    soldier.GetFrames("attack", "img/Scout/Attack", 6, (100, 100))
    soldier.GetFrames("die", "img/Scout/Dead", 19, (100, 100))

    # gom toàn bộ target list (mỗi target là (row, col))
    targets = []
    if defender1:
        targets += defender1
    if defender2:
        targets += defender2
    if defender3:
        targets += defender3

    if targets:
        path = soldier.FindWay(row, col, targets, block)   # LƯU Ý: truyền (row,col) là start
    else:
        path = []

    soldier.SetPath(path, MARGIN_X, MARGIN_Y, CELL_W, CELL_H)
    return soldier
def SpawnWizard(position):
    row, col = position

    soldier = Infantry()
    soldier.GetFrames("move", "img/Wizard/Move", 8, (200, 200),)
    soldier.GetFrames("attack", "img/Wizard/Attack", 8, (200, 200))
    soldier.GetFrames("die", "img/Wizard/Dead", 7, (100, 100),)

    # gom toàn bộ target list (mỗi target là (row, col))
    targets = []
    if defender1:
        targets += defender1
    if defender2:
        targets += defender2
    if defender3:
        targets += defender3

    if targets:
        path = soldier.FindWay(row, col, targets, block)   # LƯU Ý: truyền (row,col) là start
    else:
        path = []

    soldier.SetPath(path, MARGIN_X, MARGIN_Y, CELL_W, CELL_H)
    return soldier