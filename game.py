import sys
import math
import pygame as pg
from pygame.locals import *
from ai_agent import TroopDeploymentAgent, TowerState, UNIT_SPECS
from Army import *
from Spawn import *
from Soldier import *
from LogicInLoop import *
from game_menu import GameMenu
pg.init()
pg.font.init()


#
fpsclock = pg.time.Clock()
fps = 60

selected_center = None
soldiers = []
defenders = []
SpawnDef(defenders)
selected_unit = None
effects = []
ai_mode = "--ai-demo" in sys.argv
ai_agent = TroopDeploymentAgent(block)

last_spawn_time = 0
spawn_cooldown = 500
last_unit_type = None

message = ""
message_time = 0
message_duration = 2000
menu = GameMenu(display, fpsclock)
action = "start" if ai_mode else menu.show()
if action == "quit":
    pg.quit()
    sys.exit()

gold = 1000
font = pg.font.SysFont("consolas", 24, bold=True)
ui_font = pg.font.SysFont("consolas", 22, bold=True)
small_font = pg.font.SysFont("consolas", 18)

exit_rect = pg.Rect(display.get_width() - 132, 12, 112, 42)
unit_panel = pg.Rect(MARGIN_X, MARGIN_Y + MAP_H + 12, MAP_W, min(82, display.get_height() - (MARGIN_Y + MAP_H + 18)))
unit_data = [
    ("wizard", "1", "Wizard", 150),
    ("golem", "2", "Golem", 300),
    ("scout", "3", "Scout", 200),
    ("crazy", "4", "Crazy", 120),
]
unit_costs = {unit_type: spec["cost"] for unit_type, spec in UNIT_SPECS.items()}
unit_gap = 10
unit_card_w = (unit_panel.width - 36 - unit_gap * (len(unit_data) - 1)) // len(unit_data)
unit_buttons = {
    unit: pg.Rect(unit_panel.x + 18 + index * (unit_card_w + unit_gap), unit_panel.y + 16, unit_card_w, unit_panel.height - 28)
    for index, (unit, _, _, _) in enumerate(unit_data)
}


def tower_state(defender):
    tower_type = {
        "DefNor": "normal",
        "DefEvil": "evil",
        "DefKing": "king",
    }.get(defender.__class__.__name__, "normal")
    return TowerState(defender.pos, tower_type, max(0, int(defender.hp)))


def active_tower_states():
    return [tower_state(defender) for defender in defenders if defender.alive and defender.hp > 0]


def create_soldier(unit_type, row, col):
    if unit_type == "wizard":
        return SpawnWizard((row, col))
    if unit_type == "golem":
        return SpawnGolem((row, col))
    if unit_type == "scout":
        return SpawnScout((row, col))
    if unit_type == "crazy":
        return SpawnCrazy((row, col))
    return None


def deploy_unit(unit_type, row, col, current_time, enforce_cooldown=True):
    global gold, message, message_time, last_spawn_time, last_unit_type, selected_center

    selected_center = (col * CELL_W + CELL_W // 2, row * CELL_H + CELL_H // 2)
    if unit_type not in unit_costs:
        return False

    if gold < unit_costs[unit_type]:
        message = "Not enough gold!"
        message_time = current_time
        return False

    if enforce_cooldown and current_time - last_spawn_time < spawn_cooldown:
        remain = (spawn_cooldown - (current_time - last_spawn_time)) / 1000
        message = f"Please wait {remain:.1f}s before spawning!"
        message_time = current_time
        return False

    new_soldier = create_soldier(unit_type, row, col)
    if new_soldier is None or not new_soldier.path:
        message = "No valid path from this cell."
        message_time = current_time
        return False

    gold -= new_soldier.price
    soldiers.append(new_soldier)
    add_ring_effect(row, col, (112, 224, 158))
    add_particles(row, col, (245, 205, 80), count=14)
    stats[unit_type]["deployed"] += 1
    stats[unit_type]["total_path"] += len(new_soldier.path)
    message = ""
    last_spawn_time = current_time
    last_unit_type = unit_type
    return True


def draw_exit_button(surface):
    hover = exit_rect.collidepoint(pg.mouse.get_pos())
    color = (210, 68, 68) if hover else (170, 48, 48)
    pg.draw.rect(surface, (0, 0, 0), exit_rect.move(0, 4), border_radius=8)
    pg.draw.rect(surface, color, exit_rect, border_radius=8)
    pg.draw.rect(surface, (245, 185, 185), exit_rect, width=2, border_radius=8)
    text = ui_font.render("Exit", True, (255, 255, 255))
    surface.blit(text, text.get_rect(center=exit_rect.center))


def draw_unit_panel(surface, selected):
    panel_surface = pg.Surface(unit_panel.size, pg.SRCALPHA)
    panel_surface.fill((18, 22, 28, 232))
    pg.draw.rect(panel_surface, (95, 112, 130), panel_surface.get_rect(), width=2, border_radius=10)
    surface.blit(panel_surface, unit_panel.topleft)

    for unit, key, label, cost in unit_data:
        rect = unit_buttons[unit]
        is_selected = selected == unit
        hover = rect.collidepoint(pg.mouse.get_pos())
        bg = (80, 98, 116) if is_selected else (42, 49, 58)
        if hover and not is_selected:
            bg = (55, 64, 76)

        pg.draw.rect(surface, (0, 0, 0), rect.move(0, 4), border_radius=10)
        pg.draw.rect(surface, bg, rect, border_radius=10)
        border = (245, 190, 70) if is_selected else (105, 121, 140)
        pg.draw.rect(surface, border, rect, width=3 if is_selected else 2, border_radius=10)

        medal = pg.Rect(rect.x + 12, rect.y + 10, 34, 34)
        pg.draw.ellipse(surface, (28, 31, 37), medal)
        pg.draw.ellipse(surface, (232, 194, 92), medal, width=2)

        card_font = ui_font if rect.width >= 145 else small_font
        key_text = ui_font.render(key, True, (255, 255, 255))
        name_text = card_font.render(label, True, (242, 245, 248))
        cost_text = small_font.render(f"{cost}g", True, (220, 224, 230))
        surface.blit(key_text, key_text.get_rect(center=medal.center))
        surface.blit(name_text, (rect.x + 58, rect.y + 10))
        surface.blit(cost_text, (rect.x + 58, rect.y + 38))


def draw_spawn_zones(surface):
    pulse = (pg.time.get_ticks() // 18) % 70
    overlay = pg.Surface((MAP_W, MAP_H), pg.SRCALPHA)
    color = (84, 184, 130, 34 + pulse // 5)
    border = (122, 224, 158, 120)

    zones = [
        pg.Rect(0, 0, MAP_W, CELL_H * 2),
        pg.Rect(0, MAP_H - CELL_H * 2, MAP_W, CELL_H * 2),
        pg.Rect(0, 0, CELL_W * 2, MAP_H),
        pg.Rect(MAP_W - CELL_W * 2, 0, CELL_W * 2, MAP_H),
    ]
    for rect in zones:
        pg.draw.rect(overlay, color, rect)
        pg.draw.rect(overlay, border, rect, width=2)

    surface.blit(overlay, (MARGIN_X, MARGIN_Y))


def draw_path_lines(surface, army_list):
    for army in army_list:
        if not army.path or army.die or army.hp <= 0:
            continue

        points = [
            (col * CELL_W + CELL_W // 2 + MARGIN_X, row * CELL_H + CELL_H // 2 + MARGIN_Y)
            for row, col in army.path[army.target_index:]
        ]
        if army.pixel_pos:
            points.insert(0, (int(army.pixel_pos[0] + CELL_W // 2), int(army.pixel_pos[1] + CELL_H // 2)))
        if len(points) >= 2:
            pg.draw.lines(surface, (31, 176, 224), False, points, 3)
            for point in points[1::3]:
                pg.draw.circle(surface, (245, 205, 80), point, 4)


def draw_defender_auras(surface, defender_list):
    overlay = pg.Surface(surface.get_size(), pg.SRCALPHA)
    for defender in defender_list:
        if not getattr(defender, "alive", False):
            continue

        center = (
            defender.pos[1] * CELL_W + CELL_W // 2 + MARGIN_X,
            defender.pos[0] * CELL_H + CELL_H // 2 + MARGIN_Y,
        )
        if defender.area:
            radius_cells = max(
                max(abs(row - defender.pos[0]), abs(col - defender.pos[1]))
                for row, col in defender.area
            )
        else:
            radius_cells = 3
        radius = max(CELL_W, radius_cells * CELL_W)

        pg.draw.circle(overlay, (220, 55, 55, 26), center, radius)
        pg.draw.circle(overlay, (240, 90, 70, 75), center, radius, width=2)

    surface.blit(overlay, (0, 0))


def add_ring_effect(row, col, color):
    center = (
        col * CELL_W + CELL_W // 2 + MARGIN_X,
        row * CELL_H + CELL_H // 2 + MARGIN_Y,
    )
    effects.append({"kind": "ring", "pos": center, "age": 0, "life": 34, "color": color})


def add_particles(row, col, color, count=18):
    center_x = col * CELL_W + CELL_W // 2 + MARGIN_X
    center_y = row * CELL_H + CELL_H // 2 + MARGIN_Y
    for index in range(count):
        angle = (index / count) * 6.283
        speed = 2.5 + (index % 5) * 0.55
        effects.append(
            {
                "kind": "particle",
                "pos": [center_x, center_y],
                "vel": [math.cos(angle) * speed, math.sin(angle) * speed],
                "age": 0,
                "life": 30 + index % 12,
                "color": color,
            }
        )


def draw_effects(surface):
    for effect in effects[:]:
        effect["age"] += 1
        progress = effect["age"] / effect["life"]
        if progress >= 1:
            effects.remove(effect)
            continue

        alpha = int(220 * (1 - progress))
        color = (*effect["color"], alpha)

        if effect["kind"] == "ring":
            radius = int(8 + progress * 54)
            pg.draw.circle(surface, color, effect["pos"], radius, width=3)
            continue

        effect["pos"][0] += effect["vel"][0]
        effect["pos"][1] += effect["vel"][1]
        effect["vel"][1] += 0.08
        pg.draw.circle(surface, color, (int(effect["pos"][0]), int(effect["pos"][1])), max(2, int(5 * (1 - progress))))


def draw_map_frame(surface):
    map_rect = pg.Rect(MARGIN_X, MARGIN_Y, MAP_W, MAP_H)
    pg.draw.rect(surface, (0, 0, 0), map_rect.inflate(26, 26), width=6, border_radius=10)
    pg.draw.rect(surface, (232, 194, 92), map_rect.inflate(8, 8), width=3, border_radius=6)
    pg.draw.rect(surface, (34, 38, 45), map_rect, width=2)


def draw_selected_cell(surface, center):
    if center is None:
        return

    x, y = center
    rect = pg.Rect(MARGIN_X + x - CELL_W // 2, MARGIN_Y + y - CELL_H // 2, CELL_W, CELL_H)
    pg.draw.rect(surface, (255, 226, 92), rect, width=4, border_radius=4)
    pg.draw.circle(surface, (255, 226, 92), rect.center, 7)


def draw_message(surface, text):
    if not text:
        return

    msg_text = font.render(text, True, (255, 238, 218))
    msg_rect = msg_text.get_rect(center=(surface.get_width() // 2, 42))
    box = msg_rect.inflate(34, 18)
    pg.draw.rect(surface, (30, 18, 18), box, border_radius=8)
    pg.draw.rect(surface, (230, 92, 74), box, width=2, border_radius=8)
    surface.blit(msg_text, msg_rect)


def draw_top_banner(surface):
    banner = pg.Rect(MARGIN_X, 10, MAP_W, 36)
    panel = pg.Surface(banner.size, pg.SRCALPHA)
    panel.fill((16, 20, 26, 185))
    surface.blit(panel, banner.topleft)

    title = ui_font.render("Clash of Strategy", True, (245, 190, 70))
    tips_text = "AI ON - heuristic deployment" if ai_mode else "Press A for AI deployment"
    tips = small_font.render(tips_text, True, (218, 224, 230))
    surface.blit(title, (banner.x + 16, banner.y + 7))
    if title.get_width() + tips.get_width() + 52 < banner.width:
        surface.blit(tips, (banner.right - tips.get_width() - 16, banner.y + 10))

while True:
    SpawnMap(display)
    draw_spawn_zones(display)
    draw_defender_auras(display, defenders)
    SpawnWall(display)
    SpawnStone(display)
    draw_path_lines(display, soldiers)
    DrawDef(display, defenders, soldiers)

    # Defer removals until after iteration.
    dead_soldiers = []
    dead_towers = []
#
    for i in soldiers:
        if i.die:
            dead_soldiers.append(i)
            continue

        i.Move(display, MARGIN_X, MARGIN_Y, CELL_W, CELL_H)

        # Play death animation before removing the unit.
        if i.hp <= 0:
            i.Die(display, i.pixel_pos, CELL_W, CELL_H)
            dead_soldiers.append(i)
            continue

        # Attack when the unit reaches the target tower.
        if len(i.path) - 1 == i.target_index:
            for j in defenders:
                if j.pos == i.path[-1]:
                    i.Attack(display, i.pixel_pos, CELL_W, CELL_H, j)

                    # Tower destroyed.
                    if j.hp <= 0 and j not in dead_towers:
                        j.Die()
                        add_particles(j.pos[0], j.pos[1], (245, 168, 58), count=28)
                        add_ring_effect(j.pos[0], j.pos[1], (245, 84, 64))
                        dead_towers.append(j)
                        gold += 2500
                    break

    # Remove destroyed objects after iteration.
    for t in dead_towers:
        if t in defenders:
            defenders.remove(t)

    for s in dead_soldiers:
        if s in soldiers:
            soldiers.remove(s)

    # Re-plan active units after a tower is destroyed.
    if dead_towers:
        from ValueSetting import defender1, defender2, defender3, block, MARGIN_X, MARGIN_Y, CELL_W, CELL_H
        targets = []
        if defender1:
            targets += defender1
        if defender2:
            targets += defender2
        if defender3:
            targets += defender3

        if targets:
            for soldier in soldiers:
                row, col = soldier.GetCell(CELL_W, CELL_H, MARGIN_X, MARGIN_Y)
                new_path = soldier.FindWay(row, col, targets, block)
                if new_path:
                    soldier.SetPath(new_path, MARGIN_X, MARGIN_Y, CELL_W, CELL_H)
                    stats[soldier.type_name]["total_path"] += len(soldier.path)
                    soldier.SetState("move")
        else:
            for soldier in soldiers:
                soldier.SetState("idle")

    # HUD
    draw_effects(display)
    draw_selected_cell(display, selected_center)
    draw_map_frame(display)
    draw_top_banner(display)
    DrawStats(display, stats)
    gold_text = font.render(f"Gold: {gold}", True, (255, 215, 0))
    gold_rect = gold_text.get_rect(topright=(exit_rect.left - 22, 22))
    pg.draw.rect(display, (26, 29, 35), gold_rect.inflate(24, 12), border_radius=8)
    pg.draw.rect(display, (118, 104, 58), gold_rect.inflate(24, 12), width=2, border_radius=8)
    display.blit(gold_text, gold_rect)
    draw_unit_panel(display, selected_unit)
    draw_exit_button(display)

    # Timed warning message
    if message and pg.time.get_ticks() - message_time < message_duration:
        draw_message(display, message)

    # Win condition
    if len(defenders) <= 0:
        victory_text = font.render("Victory! All towers destroyed!", True, (255, 255, 0))
        victory_rect = victory_text.get_rect(center=(display.get_width() // 2, display.get_height() // 2))
        pg.draw.rect(display, (24, 28, 34), victory_rect.inflate(54, 28), border_radius=10)
        pg.draw.rect(display, (245, 190, 70), victory_rect.inflate(54, 28), width=3, border_radius=10)
        display.blit(victory_text, victory_rect)
        pg.display.update()
        pg.time.wait(3000)
        pg.quit()
        sys.exit()

    current_time = pg.time.get_ticks()
    if ai_mode and current_time - last_spawn_time >= spawn_cooldown:
        action = ai_agent.choose_action(gold, active_tower_states())
        if action and deploy_unit(action.unit_type, action.spawn_cell[0], action.spawn_cell[1], current_time, enforce_cooldown=False):
            ai_agent.record_deployment(action)
            selected_unit = action.unit_type
            message = f"AI deployed {action.unit_type} -> {action.target_cell}"
            message_time = current_time

    # Input handling
    for event in pg.event.get():
        if event.type == QUIT:
            pg.quit()
            sys.exit()
        elif event.type == KEYDOWN:
            if event.key == pg.K_ESCAPE:
                pg.quit()
                sys.exit()
            elif event.key == pg.K_1:
                selected_unit = "wizard"
            elif event.key == pg.K_2:
                selected_unit = "golem"
            elif event.key == pg.K_3:
                selected_unit = "scout"
            elif event.key == pg.K_4:
                selected_unit = "crazy"
            elif event.key == pg.K_a:
                ai_mode = not ai_mode
                message = "AI deployment enabled" if ai_mode else "AI deployment disabled"
                message_time = pg.time.get_ticks()

        elif event.type == MOUSEBUTTONDOWN and event.button == 1:
            mx, my = pg.mouse.get_pos()
            if exit_rect.collidepoint(event.pos):
                pg.quit()
                sys.exit()

            clicked_unit = None
            for unit, rect in unit_buttons.items():
                if rect.collidepoint(event.pos):
                    clicked_unit = unit
                    break
            if clicked_unit:
                selected_unit = clicked_unit
                continue

            if MARGIN_X <= mx < MARGIN_X + MAP_W and MARGIN_Y <= my < MARGIN_Y + MAP_H:
                col = (mx - MARGIN_X) // CELL_W
                row = (my - MARGIN_Y) // CELL_H
                selected_center = (col * CELL_W + CELL_W // 2,
                                   row * CELL_H + CELL_H // 2)
                # Validate spawn zone, cost, and cooldown.
                if (row >= 0 and (col < 2 or col > 17)) or (col >= 0 and (row < 2 or row > 17)):
                    if selected_unit not in unit_costs:
                        continue
                    deploy_unit(selected_unit, row, col, pg.time.get_ticks(), enforce_cooldown=True)

    pg.display.update()
    fpsclock.tick(fps)
