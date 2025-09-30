import sys
import pygame as pg
from pygame.locals import *
from Army import *
import random

pg.init()

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)

MAP_W, MAP_H = 1000, 1000
ROWS, COLS = 20, 20
CELL_W, CELL_H = MAP_W // COLS, MAP_H // ROWS  

WIN_W, WIN_H = 2000, 1100
MARGIN_X = (WIN_W - MAP_W) // 2   # = 500
MARGIN_Y = (WIN_H - MAP_H) // 2   # = 50

display = pg.display.set_mode((WIN_W, WIN_H))
pg.display.set_caption("Clash of Clans shopee")

tileset = pg.image.load("img/a.png").convert_alpha()
#Neu loi thi xoa FinalExamAI2025/ thay bang duong dan khac

TILE_W, TILE_H = 32, 32

fpsclock = pg.time.Clock()
fps = 60

selected_center = None

def get_tile_image(tile_x, tile_y, scale=(CELL_W, CELL_H)):
    """
    Trả về Surface của tile tại (tile_x, tile_y) trong tileset.
    Nếu scale=(w,h) thì scale về kích thước mong muốn (mặc định = 1 ô).
    """
    rect = pg.Rect(tile_x * TILE_W, tile_y * TILE_H, TILE_W, TILE_H)
    tile = pg.Surface((TILE_W, TILE_H), pg.SRCALPHA)
    tile.blit(tileset, (0, 0), rect)

    if scale:
        tile = pg.transform.scale(tile, scale)

    return tile

def grid_to_pixel(row, col):
    """Chuyển từ tọa độ ô (row, col) sang tọa độ tâm pixel (x, y)."""
    x = col * CELL_W + CELL_W // 2 + MARGIN_X
    y = row * CELL_H + CELL_H // 2 + MARGIN_Y
    return (x, y)

def draw_tile(display, tile, row, col):
    """Vẽ tile tại ô (row, col) trên bản đồ."""
    center_x, center_y = grid_to_pixel(row, col)
    rect = tile.get_rect(center=(center_x, center_y))
    display.blit(tile, rect)

tile1 = get_tile_image(0, 0)  #co
tile2 = get_tile_image(0, 27) #tuong ngang
tile3 = get_tile_image(0, 26) #tuong doc
tile4 = get_tile_image(2, 26) #goc tren trai
tile5 = get_tile_image(3, 26) #goc tren phai
tile6 = get_tile_image(2, 27) #goc duoi trai
tile7 = get_tile_image(3, 27) #goc duoi phai
tile8 = get_tile_image(6, 131)#stone1
tile9 = get_tile_image(5, 5)  #stone2
tile10 = get_tile_image(2, 8) #stone3
tile11 = get_tile_image(0,5) #door

tileH1 = get_tile_image(3, 118)
tileH2 = get_tile_image(4, 118)
tileH3 = get_tile_image(4, 117)
tileH4 = get_tile_image(3, 117)




grid_surface = pg.Surface((MAP_W, MAP_H))
grid_surface.fill(WHITE)

for x in range(0, MAP_W, CELL_W):
    pg.draw.line(grid_surface, BLACK, (x, 0), (x, MAP_H))
for y in range(0, MAP_H, CELL_H):
    pg.draw.line(grid_surface, BLACK, (0, y), (MAP_W, y))

img1 = pg.Surface((CELL_W, CELL_H))
img1.fill((255, 0, 0))
infan = Infantry(img1)

img2 = pg.Surface((CELL_W, CELL_H))
img2.fill((255,255,255))
command = Commander(img2)

img3 = pg.Surface((CELL_W, CELL_H))
img3.fill((100,100,100))
scout = Scout(img3)

img4 = pg.Surface((CELL_W, CELL_H))
img4.fill((125,125,125))
crazy = Crazy(img4)



block = [(2, 2), (3, 2), (4, 2), (5, 2), (6, 2), (8, 2), (9, 2), (10, 2), (11, 2), (13, 2), (14, 2), (15, 2) , 
         (16, 2) , (17, 2) , (2, 3) , (10, 3) , (15, 3) , (17, 3) , (2, 4) , (3, 4) , (4, 4) , (6, 4) , (7, 4) , (8, 4) , 
         (9, 4) , (10, 4) , (11, 4) , (12, 4) , (13, 4) , (14, 4) , (15, 4) , (4, 5) , (6, 5) , (15, 5) , (17, 5) , (2, 6) , 
         (4, 6) , (6, 6) , (8, 6) , (9, 6) , (11, 6) , (12, 6) , (13, 6) , (15, 6) , (17, 6) , (2, 7) , (4, 7) , (6, 7) , 
         (13, 7) , (15, 7) , (17, 7) , (4, 8) , (5, 8) , (6, 8) , (7, 8) , (8, 8) , (9, 8) , (10, 8) , (11, 8) , (13, 8) , 
         (15, 8) , (17, 8) , (2, 9) , (4, 9) , (8, 9) , (11, 9) , (13, 9) , (15, 9) , (17, 9) , (2, 10) , (4, 10) , (6, 10) , 
         (7, 10) , (8, 10) , (11, 10) , (13, 10) , (14, 10) , (15, 10) , (17, 10) , (2, 11) , (4, 11) , (6, 11) , (8, 11) , 
         (9, 11) , (10, 11) , (11, 11) , (15, 11) , (17, 11) , (2, 12) , (4, 12) , (6, 12) , (9, 12) , (11, 12) , (12, 12) , 
         (13, 12) , (15, 12) , (16, 12) , (17, 12) , (2, 13) , (4, 13) , (6, 13) , (9, 13) , (15, 13) , (17, 13) , (2, 14) , 
         (4, 14) , (6, 14) , (9, 14) , (12, 14) , (13, 14) , (15, 14) , (17, 14) , (2, 15) , (4, 15) , (6, 15) , (7, 15) , 
         (9, 15) , (10, 15) , (11, 15) , (12, 15) , (15, 15) , (17, 15) , (2, 16) , (17, 16) , (2, 17) , (4, 17) , (5, 17) , 
         (6, 17) , (7, 17) , (8, 17) , (9, 17) , (10, 17) , (12, 17) , (13, 17) , (14, 17) , (16, 17) , (17, 17) , 
         ]

vertical= [(3, 2), (4, 2), (5, 2), (6, 2),(8, 2), (9, 2), (11, 2), (13, 2), (14, 2), (16, 2), (3, 4) ,(7, 4) , (8, 4) ,(11, 4), 
           (12, 4) , (13, 4) , (14, 4), (9, 4) ,(5, 8) ,(9, 8) , (10, 8), (7, 8) ,(7, 10), (14, 10), (10, 11), (12, 12), (13, 12), (16, 12),
           (13, 14) ,(7, 15), (10, 15) , (11, 15) ,(4, 17) , (5, 17), (6, 17) , (7, 17) , (8, 17) , (9, 17) , (10, 17) ,(12, 17) , 
           (13, 17) , (14, 17) , (16, 17),(8, 6) , (9, 6) ,(11, 6) , (12, 6), (10, 2), (10, 4), (15, 2), (6, 8),(8, 8),(9, 11)  
]
nowall = [(2, 2),(6, 4),(12, 14),(9, 11),(6, 10),
          (2, 4),(6, 15),(9, 15),(13, 10),(11, 12),(8, 11),(6, 8),
          (17, 2),(4, 4),(13, 6),(11, 8), (15, 4),(8, 10),(15, 10),
          (17, 17),(12, 15),(8, 10),(15, 10),
          (10, 3),(15, 3),(16, 12),(2, 6),(2, 7),(2, 17),(10, 11), (8, 9),(5, 8)
          ]
onLeft = [(2, 2),(6, 4),(12, 14),(8, 8),(9, 11),(6, 10)]
onRight = [(2, 4),(6, 15),(9, 15),(13, 10),(11, 12),(8, 11),(6, 8)]
downLeft = [(17, 2),(4, 4),(13, 6),(11, 8), (15, 4),(8, 10),(15, 10)]
downRight = [(17, 17),(12, 15),(11, 11),(8, 10),(15, 10)]
stone = [(10, 3),(15, 3),(16, 12),(2, 6),(2, 7),(2, 17),(5, 8)]
door = [(10, 11), (8, 9)]

path1 = infan.FindWay(19, 0, 7, 9, block)
infan.SetPath(path1,MARGIN_X, MARGIN_Y, CELL_W, CELL_H)

path2 = command.FindWay(19, 0, 7, 9, block)
command.SetPath(path2, MARGIN_X, MARGIN_Y, CELL_W, CELL_H)

path3 = scout.FindWay(19, 0, 7, 9, block)
scout.SetPath(path3, MARGIN_X, MARGIN_Y, CELL_W, CELL_H)

path4 = crazy.FindWay(19, 0, 7, 9, block)
crazy.SetPath(path4, MARGIN_X, MARGIN_Y, CELL_W, CELL_H)
while True:
    display.fill(WHITE)

    display.blit(grid_surface, (MARGIN_X, MARGIN_Y))

    pg.draw.rect(display, BLACK, (MARGIN_X, MARGIN_Y, MAP_W, MAP_H), 2)

    for i in range(ROWS):
        for j in range(COLS):
                draw_tile(display, tile1, i, j)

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
    
    for i in door:
        draw_tile(display, tile11, i[0], i[1])

    for i in stone:
        draw_tile(display, tile9, i[0], i[1]) 
    infan.Move(display, MARGIN_X, MARGIN_Y, CELL_W, CELL_H)
    command.Move(display, MARGIN_X, MARGIN_Y, CELL_W, CELL_H)
    scout.Move(display, MARGIN_X, MARGIN_Y, CELL_W, CELL_H)
    crazy.Move(display, MARGIN_X, MARGIN_Y, CELL_W, CELL_H)

    if selected_center:
        pg.draw.circle(display, RED, (selected_center[0] + MARGIN_X, selected_center[1] + MARGIN_Y), 5)

    for event in pg.event.get():
        if event.type == QUIT:
            pg.quit()
            sys.exit()
        elif event.type == MOUSEBUTTONDOWN and event.button == 1:
            mx, my = pg.mouse.get_pos()

            if MARGIN_X <= mx < MARGIN_X + MAP_W and MARGIN_Y <= my < MARGIN_Y + MAP_H:
                col = (mx - MARGIN_X) // CELL_W
                row = (my - MARGIN_Y) // CELL_H
                selected_center = (col * CELL_W + CELL_W // 2,
                                   row * CELL_H + CELL_H // 2)
                print(f"Click tại ô ({row}, {col}), tâm = {selected_center}")

    pg.display.update()
    fpsclock.tick(fps)
