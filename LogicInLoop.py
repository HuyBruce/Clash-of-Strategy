from ValueSetting import *

def pixel_to_cell(px, py, offset_x, offset_y, cell_w, cell_h):
    col = int((px - offset_x) // cell_w)
    row = int((py - offset_y) // cell_h)
    return (row, col)

def DrawDef(display, defenders, soliders):
    for i in defenders:
        i.DetectAndAttack(soliders, CELL_W, CELL_H)
        i.DrawSelf(display, MARGIN_X, MARGIN_Y, CELL_W, CELL_H)