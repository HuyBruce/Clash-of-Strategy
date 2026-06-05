import pygame as pg
pg.init()

ROWS, COLS = 20, 20
screen_info = pg.display.Info()
SCREEN_W = screen_info.current_w or 1366
SCREEN_H = screen_info.current_h or 768

WIN_W = max(760, min(1600, SCREEN_W - 80))
WIN_H = max(620, min(920, SCREEN_H - 100))

HUD_TOP = 64
HUD_BOTTOM = 98
target_map_size = min(900, WIN_W - 80, WIN_H - HUD_TOP - HUD_BOTTOM)
CELL_W = CELL_H = max(20, target_map_size // COLS)
MAP_W, MAP_H = CELL_W * COLS, CELL_H * ROWS

MARGIN_X = (WIN_W - MAP_W) // 2
MARGIN_Y = HUD_TOP
TILE_W, TILE_H = 32, 32
display = pg.display.set_mode((WIN_W, WIN_H))
pg.display.set_caption("Clash of Strategy")
tileset = pg.image.load("img/a.png").convert_alpha()



stats = {
    "wizard": {"deployed": 0, "damage_done": 0, "damage_taken": 0, "total_path": 0},
    "golem": {"deployed": 0, "damage_done": 0, "damage_taken": 0, "total_path": 0},
    "scout": {"deployed": 0, "damage_done": 0, "damage_taken": 0, "total_path": 0},
    "crazy": {"deployed": 0, "damage_done": 0, "damage_taken": 0, "total_path": 0},
}


def get_tile_image(tile_x, tile_y, scale=(CELL_W, CELL_H)):
    rect = pg.Rect(tile_x * TILE_W, tile_y * TILE_H, TILE_W, TILE_H)
    tile = pg.Surface((TILE_W, TILE_H), pg.SRCALPHA)
    tile.blit(tileset, (0, 0), rect)

    if scale:
        tile = pg.transform.scale(tile, scale)

    return tile

def grid_to_pixel(row, col):
    x = col * CELL_W + CELL_W // 2 + MARGIN_X
    y = row * CELL_H + CELL_H // 2 + MARGIN_Y
    return (x, y)

def draw_tile(display, tile, row, col):
    center_x, center_y = grid_to_pixel(row, col)
    rect = tile.get_rect(center=(center_x, center_y))
    display.blit(tile, rect)

grid_surface = pg.Surface((MAP_W, MAP_H))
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


tileDef1Up = get_tile_image(3, 115)
tileDef1Down = get_tile_image(3, 116)
tileDef1 = (tileDef1Down, tileDef1Up)
tileDef2Up = get_tile_image(4, 115)
tileDef2Down = get_tile_image(4, 116)
tileDef2 = (tileDef2Down, tileDef2Up)
tileDef3Up = get_tile_image(4, 113)
tileDef3Down = get_tile_image(4,114)
tileDef3 = (tileDef3Down, tileDef3Up)

block = [(2, 2), (3, 2), (4, 2), (5, 2), (6, 2), (8, 2), (9, 2), (10, 2), (11, 2), (13, 2), (14, 2), (15, 2) , 
         (16, 2) , (17, 2) , (2, 3) , (10, 3) , (15, 3) , (17, 3) , (2, 4) , (3, 4) , (4, 4) , (6, 4) , (7, 4) , (8, 4) , 
         (9, 4) , (10, 4) , (11, 4) , (12, 4) , (13, 4) , (14, 4) , (15, 4) , (4, 5) , (6, 5) , (15, 5) , (17, 5) , (2, 6) , 
         (4, 6) , (6, 6) , (8, 6) , (9, 6) , (11, 6) , (12, 6) , (13, 6) , (15, 6) , (17, 6) , (2, 7) , (4, 7) , (6, 7) , 
         (13, 7) , (15, 7) , (17, 7) , (4, 8) , (5, 8) , (6, 8) , (7, 8) , (8, 8) , (9, 8) , (10, 8) , (11, 8) , (13, 8) , 
         (15, 8) , (17, 8) , (2, 9) , (4, 9) , (11, 9) , (13, 9) , (15, 9) , (17, 9) , (2, 10) , (4, 10) , (6, 10) , 
         (7, 10) , (8, 10) , (11, 10) , (13, 10) , (14, 10) , (15, 10) , (17, 10) , (2, 11) , (4, 11) , (6, 11) , (8, 11) , 
         (9, 11) , (11, 11) , (15, 11) , (17, 11) , (2, 12) , (4, 12) , (6, 12) , (9, 12) , (11, 12) , (12, 12) , 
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

defender1 = [(3, 3), (9, 3), (14, 3), (16, 11),(16, 13)]
defender2 = [(14, 9), (7, 7), (5, 7)]
defender3 = [ (7, 11), (9, 9), (9, 10), (10, 10), (10, 9)]

dangerdef1 = []
dangerdef2 = []
dangerdef3 = []
# Build tower attack ranges with breadth-first expansion.
for i in defender1:
    stack = [(0, i)]
    while stack:
        (depth, node) =  stack.pop()
        if node not in dangerdef1:
            dangerdef1.append(node)
        if depth <= 3:
            stack.append((depth+1, (node[0]+1, node[1])))
            stack.append((depth+1, (node[0]-1, node[1])))
            stack.append((depth+1, (node[0], node[1]+1)))
            stack.append((depth+1, (node[0], node[1]-1)))

for i in defender2:
    stack = [(0, i)]
    while stack:
        (depth, node) =  stack.pop()
        if node not in dangerdef1:
            dangerdef1.append(node)
        if depth <= 4:
            stack.append((depth+1, (node[0]+1, node[1])))
            stack.append((depth+1, (node[0]-1, node[1])))
            stack.append((depth+1, (node[0], node[1]+1)))
            stack.append((depth+1, (node[0], node[1]-1)))

for i in defender3:
    stack = [(0, i)]
    while stack:
        (depth, node) =  stack.pop()
        if node not in dangerdef1:
            dangerdef1.append(node)
        if depth <= 5:
            stack.append((depth+1, (node[0]+1, node[1])))
            stack.append((depth+1, (node[0]-1, node[1])))
            stack.append((depth+1, (node[0], node[1]+1)))
            stack.append((depth+1, (node[0], node[1]-1)))
targets = []
if defender1:
    targets += defender1
if defender2:
    targets += defender2
if defender3:
    targets += defender3
