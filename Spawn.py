from Army import *
from ValueSetting import *
from PosSetting import *

def GetInfantry(posStart):
    soldier = Infantry()
    soldier.GetFrames("img/Crazy/Move", frame_count=19, cell_w=CELL_W, cell_h=CELL_H, frame_delay=3)
    return soldier

def GetCommander(posStart):
    solider = Commander()
    solider.GetFrames("img/Commander/Move", frame_count = 0, cell_w=CELL_W, cell_h=CELL_H, frame_delay=3)
    return solider

def GetScout(posStart):
    solider = Scout()
    solider.GetFrames("img/Scout/Move", frame_count = 0, cell_w=CELL_W, cell_h=CELL_H, frame_delay=3)
    return solider

def GetCrazy(posStart):
    solider = Crazy()
    solider.GetFrames("img/Crazy/Move", frame_count = 0, cell_w=CELL_W, cell_h=CELL_H, frame_delay=3)
    return solider