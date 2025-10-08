from ValueSetting import *
import pygame



def pixel_to_cell(px, py, offset_x, offset_y, cell_w, cell_h):
    col = int((px - offset_x) // cell_w)
    row = int((py - offset_y) // cell_h)
    return (row, col)

def DrawDef(display, defenders, soliders):
    for i in defenders:
        if not i.alive:
            defenders.remove(i)
            targets.remove(i.pos)

        i.DetectAndAttack(soliders, CELL_W, CELL_H)
        i.DrawSelf(display, MARGIN_X, MARGIN_Y, CELL_W, CELL_H)

def DrawStats(display, stats):
    font = pygame.font.SysFont("consolas", 20)
    title_color = (255, 255, 0)
    text_color = (255, 255, 255)
    header_color = (200, 200, 200)
    border_color = (255, 255, 255)
    panel_x = 10
    panel_y = 10
    col_x = [10, 150, 260, 350, 450]  # Thêm cột mới
    row_height = 25
    num_rows = len(stats) + 2
    panel_width = 520
    panel_height = 40 + num_rows * row_height + 10

    panel_surface = pygame.Surface((panel_width, panel_height), pygame.SRCALPHA)
    panel_surface.fill((0, 0, 0, 170))
    pygame.draw.rect(panel_surface, border_color, (0, 0, panel_width, panel_height), 2)

    title = font.render("Army Statistics", True, title_color)
    panel_surface.blit(title, (panel_width // 2 - title.get_width() // 2, 5))

    headers = ["Type", "Deployed", "Damage", "Tank", "Avg Path"]
    for i, h in enumerate(headers):
        txt = font.render(h, True, header_color)
        panel_surface.blit(txt, (col_x[i], 35))

    y = 60
    for unit, data in stats.items():
        avg_path = 0
        if data["deployed"] > 0:
            avg_path = data["total_path"] / data["deployed"]

        values = [
            unit,
            str(data["deployed"]),
            str(data["damage_done"]),
            str(data["damage_taken"]),
            f"{avg_path:.1f}",
        ]
        for i, v in enumerate(values):
            txt = font.render(v, True, text_color)
            panel_surface.blit(txt, (col_x[i], y))
        y += row_height

    display.blit(panel_surface, (panel_x, panel_y))
def find_defender_obj(pos, defenders):
    """
    Tìm và trả về object Defender tương ứng với vị trí (row, col).
    Nếu không tìm thấy thì trả về None.
    """
    if not defenders or pos is None:
        return None

    for d in defenders:
        if not hasattr(d, "pos"):
            continue
        if d.pos == pos:
            return d

    return None
