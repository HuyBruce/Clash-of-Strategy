import pygame
import os
from ValueSetting import *
class Army:
    def __init__(self, price, hp, armor, damage, speed):
        self.price = price
        self.hp = hp
        self.armor = armor
        self.damage = damage
        self.speed = speed
        self.die = False
        self.max_hp = hp
        self.type_name = None

        self.frames = {
            "move_r": [], "move_l": [],
            "attack_r": [], "attack_l": [],
            "die_r": [], "die_l": []
        }

        self.state = "move"      
        self.current_frame = 0
        self.frame_delay = 5
        self.frame_tick = 0
        self.facing_right = True

        self.path = []
        self.target_index = 0
        self.pixel_pos = None

        self.last_damage_time = 0
    def FindWay(self, startx, starty, listGoal, banWay):
        return None

    def GetFrames(self, action, link, frame_count, size=(100,100), frame_delay=5):
        frames_r = []
        base = os.path.normpath(link)
        for i in range(frame_count):
            file_path = os.path.join(base, f"{i}.png")
            if not os.path.exists(file_path):
                print(f"[Army] Không tìm thấy frame: {file_path}")
                continue
            img = pygame.image.load(file_path).convert_alpha()
            img = pygame.transform.scale(img, size)
            frames_r.append(img)

        if not frames_r:
            raise ValueError(f"Không load được frame nào cho {action} từ {link}")

        self.frames[f"{action}_r"] = frames_r
        self.frames[f"{action}_l"] = [pygame.transform.flip(f, True, False) for f in frames_r]

        self.frame_delay = max(1, int(frame_delay))

    def SetState(self, new_state):
        if new_state != self.state:
            self.state = new_state
            self.current_frame = 0
            self.frame_tick = 0

    def DrawFrame(self, display, pos, cell_w, cell_h):
        if self.die:
            return
        key = f"{self.state}_{'r' if self.facing_right else 'l'}"
        if not self.frames[key]:
            return

        self.frame_tick += 1
        if self.frame_tick >= self.frame_delay:
            self.frame_tick = 0
            self.current_frame = (self.current_frame + 1) % len(self.frames[key])

        frame = self.frames[key][self.current_frame]
        fr_w, fr_h = frame.get_size()
        draw_x = int(pos[0] + (cell_w - fr_w) // 2)
        draw_y = int(pos[1] + (cell_h - fr_h) // 2)
        display.blit(frame, (draw_x, draw_y))

    def DrawHP(self, display, pos, cell_w, cell_h):
        if self.hp <= 0:
            return

        bar_width = cell_w // 2
        bar_height = 5
        bar_x = int(pos[0] + (cell_w - bar_width) // 2)
        bar_y = int(pos[1] - 10)

        hp_ratio = max(0, self.hp / self.max_hp)

        pygame.draw.rect(display, (0, 0, 0), (bar_x - 1, bar_y - 1, bar_width + 2, bar_height + 2))
        pygame.draw.rect(display, (200, 0, 0), (bar_x, bar_y, bar_width, bar_height))
        pygame.draw.rect(display, (0, 200, 0), (bar_x, bar_y, int(bar_width * hp_ratio), bar_height))

    def DrawWithHP(self, display, pos, cell_w, cell_h):
        if self.die:
            return
        self.DrawFrame(display, pos, cell_w, cell_h)
        if self.state != "die" and self.hp > 0:
            self.DrawHP(display, pos, cell_w, cell_h)

    def Move(self, display, offset_x, offset_y, cell_w, cell_h):
        if self.state != "move":
            return

        if not self.path:
            return

        if self.target_index >= len(self.path):
            last_cell = self.path[-1]
            last_px = (
                last_cell[1] * cell_w + offset_x,
                last_cell[0] * cell_h + offset_y
            )
            self.DrawWithHP(display, last_px, cell_w, cell_h)
            return

        target_cell = self.path[self.target_index]
        target_px = (
            target_cell[1] * cell_w + offset_x,
            target_cell[0] * cell_h + offset_y
        )

        if self.pixel_pos is None:
            start_cell = self.path[0]
            self.pixel_pos = (
                start_cell[1] * cell_w + offset_x,
                start_cell[0] * cell_h + offset_y
            )

        dx = target_px[0] - self.pixel_pos[0]
        dy = target_px[1] - self.pixel_pos[1]

        if dx > 0:
            self.facing_right = True
        elif dx < 0:
            self.facing_right = False

        dist = (dx**2 + dy**2) ** 0.5
        if dist <= self.speed:
            self.pixel_pos = target_px
            self.target_index += 1
        else:
            self.pixel_pos = (
                self.pixel_pos[0] + self.speed * dx / dist,
                self.pixel_pos[1] + self.speed * dy / dist
            )

        self.DrawWithHP(display, self.pixel_pos, cell_w, cell_h)


    def Attack(self, display, pos, cell_w, cell_h, defend):
        if self.die or defend is None:
            return

        attack_speed = 1500
        current_time = pygame.time.get_ticks()
        if not hasattr(self, "last_attack_time"):
            self.last_attack_time = 0

        # Tốc độ đánh
        if current_time - self.last_attack_time < attack_speed:
            self.SetState("attack")
            self.DrawWithHP(display, pos, cell_w, cell_h)
            return

        # Cập nhật frame attack
        self.last_attack_time = current_time
        self.SetState("attack")
        self.DrawWithHP(display, pos, cell_w, cell_h)

        # Gây sát thương
        defend.hp -= self.damage
        stats[self.type_name]["damage_done"] += self.damage

        # Nếu trụ chết
        if defend.hp <= 0:
            defend.Die()  # trụ bị xoá khỏi danh sách defender1/2/3

            # --- tìm lại trụ gần nhất còn sống ---
            from ValueSetting import defender1, defender2, defender3, block, MARGIN_X, MARGIN_Y, CELL_W, CELL_H

            # gom toàn bộ vị trí trụ còn sống
            targets = []
            if defender1:
                targets += defender1
            if defender2:
                targets += defender2
            if defender3:
                targets += defender3

            # nếu vẫn còn trụ khác -> replan
            if targets:
                row, col = self.GetCell(cell_w, cell_h, MARGIN_X, MARGIN_Y)
                new_path = self.FindWay(row, col, targets, block)
                if new_path:
                    self.SetPath(new_path, MARGIN_X, MARGIN_Y, CELL_W, CELL_H)
                    self.SetState("move")  # chuyển sang di chuyển tới trụ mới
            else:
                self.SetState("idle")
    def Die(self, display, pos, cell_w, cell_h):
        self.SetState("die")
        self.DrawFrame(display, pos, cell_w, cell_h)
        if self.current_frame == len(self.frames[f"die_{'r' if self.facing_right else 'l'}"]) - 1:
            self.die = True

    def SetPath(self, path, offset_x, offset_y, cell_w, cell_h):
        if path:
            self.path = path
            self.target_index = 1
            start_cell = path[0]
            self.pixel_pos = (
                start_cell[1] * cell_w + offset_x,
                start_cell[0] * cell_h + offset_y
            )

    def GetCell(self, cell_w, cell_h, offset_x, offset_y):
        if self.pixel_pos is None:
            return None

        px, py = self.pixel_pos

        col = int((px - offset_x) // cell_w)
        row = int((py - offset_y) // cell_h)

        return (row, col)
