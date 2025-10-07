import pygame
import os

class Army:
    def __init__(self, price, hp, armor, damage, speed):
        self.price = price
        self.hp = hp
        self.armor = armor
        self.damage = damage
        self.speed = speed
        self.die = False
        self.max_hp = hp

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

    def GetFrames(self, action, link, frame_count, size=(100,100), frame_delay=5):
        """
        action: "move", "attack", "die"
        link: folder chứa các frame (0.png, 1.png, ...)
        """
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
        """Chuyển trạng thái (move/attack/die)"""
        if new_state != self.state:
            self.state = new_state
            self.current_frame = 0
            self.frame_tick = 0

    def DrawFrame(self, display, pos, cell_w, cell_h):
        """Vẽ frame animation"""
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
        """Vẽ thanh HP nhỏ trên đầu nhân vật"""
        if self.hp <= 0:
            return

        bar_width = cell_w // 2
        bar_height = 5
        bar_x = int(pos[0] + (cell_w - bar_width) // 2)
        bar_y = int(pos[1] - 10)

        hp_ratio = max(0, self.hp / self.max_hp)

        # viền đen
        pygame.draw.rect(display, (0, 0, 0), (bar_x - 1, bar_y - 1, bar_width + 2, bar_height + 2))
        # nền đỏ
        pygame.draw.rect(display, (200, 0, 0), (bar_x, bar_y, bar_width, bar_height))
        # máu xanh theo % HP
        pygame.draw.rect(display, (0, 200, 0), (bar_x, bar_y, int(bar_width * hp_ratio), bar_height))

    def DrawWithHP(self, display, pos, cell_w, cell_h):
        """Vẽ frame + thanh máu"""
        self.DrawFrame(display, pos, cell_w, cell_h)
        if self.state != "die" and self.hp > 0:   # khi chết thì ẩn máu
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

    def Attack(self, display, pos, cell_w, cell_h):
        self.SetState("attack")
        self.DrawWithHP(display, pos, cell_w, cell_h)

    def Die(self, display, pos, cell_w, cell_h):
        self.SetState("die")
        self.DrawFrame(display, pos, cell_w, cell_h)

        # sau khi chạy hết frame chết thì đánh dấu xóa lính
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
        """
        Trả về (row, col) ô mà lính đang đứng dựa vào self.pixel_pos (pixel tuyệt đối).
        cell_w, cell_h: kích thước ô
        offset_x, offset_y: pixel offset của map trên màn hình (MARGIN_X, MARGIN_Y)
        """
        if self.pixel_pos is None:
            return None

        px, py = self.pixel_pos  # px = horizontal (x), py = vertical (y)

        # Chuyển về tọa độ relative trên bản đồ rồi lấy floor để ra chỉ số ô
        col = int((px - offset_x) // cell_w)
        row = int((py - offset_y) // cell_h)

        return (row, col)
