from ValueSetting import *
import pygame


def pixel_to_cell(px, py, offset_x, offset_y, cell_w, cell_h):
    col = int((px - offset_x) // cell_w)
    row = int((py - offset_y) // cell_h)
    return (row, col)


def DrawDef(display, defenders, soldiers):
    for defender in defenders[:]:
        if not defender.alive:
            defenders.remove(defender)
            if defender.pos in targets:
                targets.remove(defender.pos)
            continue

        defender.DetectAndAttack(soldiers, CELL_W, CELL_H)
        defender.DrawSelf(display, MARGIN_X, MARGIN_Y, CELL_W, CELL_H)


def DrawStats(display, stats):
    font = pygame.font.SysFont("consolas", 16, bold=True)
    title_color = (245, 190, 70)
    text_color = (235, 240, 245)
    header_color = (164, 176, 190)
    border_color = (96, 112, 132)

    panel_y = 10
    row_height = 23
    num_rows = len(stats) + 2
    panel_width = 274
    panel_height = 42 + num_rows * row_height + 10
    col_x = [12, 72, 116, 166, 218]

    available_left = MARGIN_X - 18
    compact = available_left < 230
    if compact:
        panel_width = max(112, available_left)
        col_x = [10, max(66, panel_width - 44)]

    panel_x = max(8, MARGIN_X - panel_width - 12)
    panel_surface = pygame.Surface((panel_width, panel_height), pygame.SRCALPHA)
    panel_surface.fill((18, 22, 28, 220))
    pygame.draw.rect(panel_surface, border_color, (0, 0, panel_width, panel_height), 2, border_radius=8)

    title = font.render("Army Stats", True, title_color)
    panel_surface.blit(title, (panel_width // 2 - title.get_width() // 2, 8))

    headers = ["Unit", "No"] if compact else ["Unit", "No", "Dmg", "Tank", "Path"]
    for index, header in enumerate(headers):
        text = font.render(header, True, header_color)
        panel_surface.blit(text, (col_x[index], 34))

    y = 58
    for unit, data in stats.items():
        avg_path = 0
        if data["deployed"] > 0:
            avg_path = data["total_path"] / data["deployed"]

        values = [unit[:5], str(data["deployed"])]
        if not compact:
            values.extend([
                str(data["damage_done"]),
                str(data["damage_taken"]),
                f"{avg_path:.1f}",
            ])

        row_rect = pygame.Rect(8, y - 4, panel_width - 16, row_height)
        pygame.draw.rect(panel_surface, (31, 37, 45, 150), row_rect, border_radius=5)
        for index, value in enumerate(values):
            text = font.render(value, True, text_color)
            panel_surface.blit(text, (col_x[index], y))
        y += row_height

    display.blit(panel_surface, (panel_x, panel_y))


def find_defender_obj(pos, defenders):
    if not defenders or pos is None:
        return None

    for defender in defenders:
        if getattr(defender, "pos", None) == pos:
            return defender

    return None
