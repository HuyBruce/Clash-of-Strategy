import sys
import pygame as pg
from pygame.locals import *
from Army import *

pg.init()

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)

WIDTH, HEIGHT = 1500, 1000
ROWS, COLS = 100, 150
CELL_W, CELL_H = WIDTH // COLS, HEIGHT // ROWS  

display = pg.display.set_mode((WIDTH, HEIGHT))
pg.display.set_caption("Clash of Clans shopee")

fpsclock = pg.time.Clock()
fps = 60

selected_center = None


start_pos = (200, 200)
goal_pos = (500, 500)

img = pg.Surface((CELL_W, CELL_H))
img.fill(RED)
infan = Infantry(img)

path = infan.FindWay(*start_pos, *goal_pos)
if not path:
    print("Không tìm thấy đường đi")
    sys.exit()

player_pos = list(path[0])
target_index = 1

grid_surface = pg.Surface((WIDTH, HEIGHT))
grid_surface.fill(WHITE)

for x in range(0, WIDTH, CELL_W):
    pg.draw.line(grid_surface, BLACK, (x, 0), (x, HEIGHT))
for y in range(0, HEIGHT, CELL_H):
    pg.draw.line(grid_surface, BLACK, (0, y), (WIDTH, y))

while True:
    display.fill(WHITE)
    display.blit(grid_surface, (0, 0))

    if selected_center:
        pg.draw.circle(display, RED, selected_center, 5)

    if target_index < len(path):
        target = path[target_index]
        dx = target[0] - player_pos[0]
        dy = target[1] - player_pos[1]

        if abs(dx) > infan.speed or abs(dy) > infan.speed:
            length = (dx**2 + dy**2) ** 0.5
            if length != 0:
                player_pos[0] += infan.speed * dx / length
                player_pos[1] += infan.speed * dy / length
        else:
            player_pos = list(target)
            target_index += 1

    display.blit(img, (player_pos[0], player_pos[1]))

    for event in pg.event.get():
        if event.type == QUIT:
            pg.quit()
            sys.exit()
        elif event.type == MOUSEBUTTONDOWN and event.button == 1:
            mx, my = pg.mouse.get_pos()
            col = mx // CELL_W
            row = my // CELL_H
            center_x = col * CELL_W + CELL_W // 2
            center_y = row * CELL_H + CELL_H // 2
            selected_center = (center_x, center_y)
            print(f"Click tại ô ({row}, {col}), tâm = {selected_center}")

    pg.display.update()
    fpsclock.tick(fps)
