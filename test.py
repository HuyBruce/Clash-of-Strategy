import sys
import pygame as pg
from pygame.locals import *
from Army import Infantry, Commander, Scout, Crazy  # dùng rõ ràng
import random
import os

pg.init()

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)

MAP_W, MAP_H = 1000, 1000
ROWS, COLS = 20, 20
CELL_W, CELL_H = MAP_W // COLS, MAP_H // ROWS

WIN_W, WIN_H = 2000, 1100
MARGIN_X = (WIN_W - MAP_W) // 2
MARGIN_Y = (WIN_H - MAP_H) // 2

display = pg.display.set_mode((WIN_W, WIN_H))
pg.display.set_caption("Clash of Clans shopee")

tileset = pg.image.load("img/a.png").convert_alpha()

TILE_W, TILE_H = 32, 32

fpsclock = pg.time.Clock()
fps = 60

selected_center = None           # center pixel point (để vẽ tròn đỏ)
current_target_cell = None       # (row, col) mục tiêu cho Attack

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

# ---- tiles ----
tile1 = get_tile_image(0, 0)    # cỏ
tile2 = get_tile_image(0, 27)   # tường ngang
tile3 = get_tile_image(0, 26)   # tường dọc
tile4 = get_tile_image(2, 26)   # góc trên trái
tile5 = get_tile_image(3, 26)   # góc trên phải
tile6 = get_tile_image(2, 27)   # góc dưới trái
tile7 = get_tile_image(3, 27)   # góc dưới phải
tile8 = get_tile_image(6, 131)  # stone1
tile9 = get_tile_image(5, 5)    # stone2
tile10 = get_tile_image(2, 8)   # stone3
tile11 = get_tile_image(0, 5)   # cửa

tileDef1Up   = get_tile_image(3, 115)
tileDef1Down = get_tile_image(3, 116)
tileDef1 = (tileDef1Down, tileDef1Up)

tileDef2Up   = get_tile_image(4, 115)
tileDef2Down = get_tile_image(4, 116)
tileDef2 = (tileDef2Down, tileDef2Up)

tileDef3Up   = get_tile_image(4, 113)
tileDef3Down = get_tile_image(4, 114)
tileDef3 = (tileDef3Down, tileDef3Up)

# ---- vẽ lưới ----
grid_surface = pg.Surface((MAP_W, MAP_H))
grid_surface.fill(WHITE)
for x in range(0, MAP_W, CELL_W):
    pg.draw.line(grid_surface, BLACK, (x, 0), (x, MAP_H))
for y in range(0, MAP_H, CELL_H):
    pg.draw.line(grid_surface, BLACK, (0, y), (MAP_W, y))

# ---- map data (giữ nguyên của bạn) ----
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
         (6, 17) , (7, 17) , (8, 17) , (9, 17) , (10, 17) , (12, 17) , (13, 17) , (14, 17) , (16, 17) , (17, 17)]

vertical= [(3, 2), (4, 2), (5, 2), (6, 2),(8, 2), (9, 2), (11, 2), (13, 2), (14, 2), (16, 2), (3, 4) ,(7, 4) , (8, 4) ,(11, 4), 
           (12, 4) , (13, 4) , (14, 4), (9, 4) ,(5, 8) ,(9, 8) , (10, 8), (7, 8) ,(7, 10), (14, 10), (10, 11), (12, 12), (13, 12), (16, 12),
           (13, 14) ,(7, 15), (10, 15) , (11, 15) ,(4, 17) , (5, 17), (6, 17) , (7, 17) , (8, 17) , (9, 17) , (10, 17) ,(12, 17) , 
           (13, 17) , (14, 17) , (16, 17),(8, 6) , (9, 6) ,(11, 6) , (12, 6), (10, 2), (10, 4), (15, 2), (6, 8),(8, 8),(9, 11)]

nowall = [(2, 2),(6, 4),(12, 14),(9, 11),(6, 10),
          (2, 4),(6, 15),(9, 15),(13, 10),(11, 12),(8, 11),(6, 8),
          (17, 2),(4, 4),(13, 6),(11, 8),(15, 4),(8, 10),(15, 10),
          (17, 17),(12, 15),(8, 10),(15, 10),
          (10, 3),(15, 3),(16, 12),(2, 6),(2, 7),(2, 17),(10, 11),(8, 9),(5, 8)]

onLeft   = [(2, 2),(6, 4),(12, 14),(8, 8),(9, 11),(6, 10)]
onRight  = [(2, 4),(6, 15),(9, 15),(13, 10),(11, 12),(8, 11),(6, 8)]
downLeft = [(17, 2),(4, 4),(13, 6),(11, 8),(15, 4),(8, 10),(15, 10)]
downRight= [(17, 17),(12, 15),(11, 11),(8, 10),(15, 10)]
stone    = [(10, 3),(15, 3),(16, 12),(2, 6),(2, 7),(2, 17),(5, 8)]
door     = [(10, 11), (8, 9)]

defender1 = [(3, 3), (9, 3), (14, 3), (16, 11), (16, 13)]
defender2 = [(14, 9), (7, 7), (5, 7)]
defender3 = [(7, 9), (10, 12), (7, 11)]

# ---- tiện ích: load frames theo action, fallback nếu thiếu ----
def load_action_or_fallback(unit, action, folder, move_folder, frame_count, cell_w, cell_h, delay):
    """
    Cố gắng nạp frames cho 'action' từ 'folder'.
    Nếu folder không tồn tại hoặc rỗng -> fallback dùng frames 'move'.
    """
    try:
        # kiểm tra nhanh folder
        if folder and os.path.isdir(folder):
            unit.GetFramesAction(action, folder, frame_count, cell_w, cell_h, frame_delay=delay)
            return
        # nếu truyền vào đường dẫn không phải folder, ta vẫn thử nạp (có thể đúng)
        if folder:
            unit.GetFramesAction(action, folder, frame_count, cell_w, cell_h, frame_delay=delay)
            return
    except Exception as e:
        print(f"[{type(unit).__name__}] Không nạp được '{action}' từ {folder}: {e}")

    # fallback: dùng move
    try:
        unit.GetFramesAction(action, move_folder, frame_count, cell_w, cell_h, frame_delay=delay)
        print(f"[{type(unit).__name__}] Fallback {action} -> dùng frames move từ: {move_folder}")
    except Exception as e2:
        print(f"[{type(unit).__name__}] Fallback {action} cũng lỗi: {e2}")

# ---- tạo lính, nạp frame mới theo action ----
soldier1 = Infantry()
soldier2 = Commander()
soldier3 = Scout()
soldier4 = Crazy()

# Chỉnh đường dẫn theo thư mục của bạn (mỗi folder chứa 0.png..)
# Ở đây mình tận dụng các folder "Move" bạn đang có; attack/dead sẽ fallback sang move nếu thiếu.
wiz_move   = "img/Wizard/WizardMove"
wiz_attack = "img/Wizard/WizardAttack"   # nếu chưa có, sẽ fallback
wiz_dead   = "img/Wizard/WizardDead"     # nếu chưa có, sẽ fallback

golem_move   = "img/GlolemAsao/GlolemMove"
golem_attack = "img/GlolemAsao/GlolemAttack"
golem_dead   = "img/GlolemAsao/GlolemDead"

crazy_move   = "img/Crazy/CrazyMove"
crazy_attack = "img/Crazy/CrazyAttack"
crazy_dead   = "img/Crazy/CrazyDead"

scout_move   = "img/Scout/ScoutMove"
scout_attack = "img/Scout/ScoutAttack"
scout_dead   = "img/Scout/ScoutDead"

# Nạp frames cho từng action (frame_count/delay tùy bộ sprite)
def setup_unit(unit, move_folder, atk_folder, dead_folder, frames=19, dmove=3, datk=3, ddead=4):
    unit.GetFramesAction("move", move_folder, frames, CELL_W, CELL_H, frame_delay=dmove)
    load_action_or_fallback(unit, "attack", atk_folder, move_folder, frames, CELL_W, CELL_H, delay=datk)
    load_action_or_fallback(unit, "dead",   dead_folder, move_folder, frames, CELL_W, CELL_H, delay=ddead)
setup_unit(soldier2, golem_move, golem_attack, golem_dead, frames=19, dmove=3, datk=3, ddead=4)
setup_unit(soldier4, crazy_move, crazy_attack, crazy_dead, frames=19, dmove=3, datk=3, ddead=4)
setup_unit(soldier3, scout_move, scout_attack, scout_dead, frames=19, dmove=3, datk=3, ddead=4)
setup_unit(soldier1, wiz_move,   wiz_attack,   wiz_dead,   frames=19, dmove=3, datk=3, ddead=4)




# ---- pathfinding cho 4 lính (đích chung: (7,5)) ----
goal_r, goal_c = 7, 5

path = soldier4.FindWay(0, 0, goal_r, goal_c, block)
soldier4.SetPath(path, MARGIN_X, MARGIN_Y, CELL_W, CELL_H)

path = soldier1.FindWay(19, 0, goal_r, goal_c, block)
soldier1.SetPath(path, MARGIN_X, MARGIN_Y, CELL_W, CELL_H)

path = soldier2.FindWay(0, 19, goal_r, goal_c, block)
soldier2.SetPath(path, MARGIN_X, MARGIN_Y, CELL_W, CELL_H)

path = soldier3.FindWay(19, 19, goal_r, goal_c, block)
soldier3.SetPath(path, MARGIN_X, MARGIN_Y, CELL_W, CELL_H)

# ============================= MAIN LOOP =============================
while True:
    display.fill(WHITE)
    display.blit(grid_surface, (MARGIN_X, MARGIN_Y))
    pg.draw.rect(display, BLACK, (MARGIN_X, MARGIN_Y, MAP_W, MAP_H), 2)

    # Nền cỏ
    for i in range(ROWS):
        for j in range(COLS):
            draw_tile(display, tile1, i, j)

    # Vẽ tường/đá/cửa
    for i in block:
        if i not in vertical and i not in nowall:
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

    # Nếu có target_cell → Attack, ngược lại Move
    units = [soldier1, soldier2, soldier3, soldier4]
    for u in units:
        if u.remove_after_dead:
            continue
        if current_target_cell and not u.is_dead():
        # nếu có mục tiêu attack và chưa chết
            u.Attack(display, current_target_cell,
            MARGIN_X, MARGIN_Y, CELL_W, CELL_H, loop=True)
        elif not u.is_dead():
        # chưa chết và không attack → move
            u.Move(display, MARGIN_X, MARGIN_Y, CELL_W, CELL_H)
        else:
        # đang chết → gọi Dead mỗi frame
            u.Dead(display, MARGIN_X, MARGIN_Y, CELL_W, CELL_H)

    # Vẽ chấm đỏ ở vị trí click (nếu có)
    if selected_center:
        pg.draw.circle(display, RED, (selected_center[0] + MARGIN_X, selected_center[1] + MARGIN_Y), 5)

    # Sự kiện
    for event in pg.event.get():
        if event.type == QUIT:
            pg.quit()
            sys.exit()

        elif event.type == MOUSEBUTTONDOWN:
            mx, my = pg.mouse.get_pos()
            inside = (MARGIN_X <= mx < MARGIN_X + MAP_W) and (MARGIN_Y <= my < MARGIN_Y + MAP_H)
            if not inside:
                continue

            col = (mx - MARGIN_X) // CELL_W
            row = (my - MARGIN_Y) // CELL_H
            selected_center = (col * CELL_W + CELL_W // 2,
                               row * CELL_H + CELL_H // 2)
            print(f"Click tại ô ({row}, {col}), tâm = {selected_center}")

            if event.button == 1:  # Left click = attack
                col = (mx - MARGIN_X) // CELL_W
                row = (my - MARGIN_Y) // CELL_H
                current_target_cell = (row, col)

            elif event.button == 3:  # Right click = kill lính 1
                current_target_cell = None
                soldier1.set_state("dead")
                soldier1.dead_time = None           # reset thời điểm chết
                soldier1.remove_after_dead = False  # đảm bảo sẽ chạy lại Dead()

        elif event.type == KEYDOWN:
            if event.key == K_SPACE:
                # SPACE: huỷ Attack → quay về Move
                current_target_cell = None

    pg.display.update()
    fpsclock.tick(fps)
