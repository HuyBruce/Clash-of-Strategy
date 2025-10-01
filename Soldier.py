# Soldier.py (Army class mới)
import os
import pygame as pg

class Army:
    """
    Army chuẩn hoá animation theo action:
      - self.anims[action] = {"right": [Surface], "left": [Surface], "delay": int}
      - action: "move" | "attack" | "dead"
    Tọa độ path là (row, col); vẽ ra pixel theo:
      x = col*cell_w + offset_x, y = row*cell_h + offset_y
    """

    def __init__(self, price, hp, armor, damage, speed):
        # --- stats ---
        self.price = price
        self.hp = hp
        self.armor = armor
        self.damage = damage
        # speed: px/tick cho Move
        self.speed = speed

        # --- animation store ---
        self.anims = {
            "move":   {"right": [], "left": [], "delay": 5},
            "attack": {"right": [], "left": [], "delay": 5},
            "dead":   {"right": [], "left": [], "delay": 5},
        }
        self.frame_idx = {"move": 0, "attack": 0, "dead": 0}
        self.frame_tick = {"move": 0, "attack": 0, "dead": 0}

        # --- movement/path ---
        self.path = []          # list[(row, col)]
        self.target_index = 0
        self.pixel_pos = None   # (x, y) hiện tại theo px

        # --- state ---
        self.state = "move"     # "move" | "attack" | "dead"
        self.facing_right = True

        # --- death management ---
        self.dead_time = None           # thời điểm bắt đầu chết (ms)
        self.dead_finished = False      # đã chạy xong animation chết chưa
        self.remove_after_dead = False  # sau 3s sẽ True -> không vẽ nữa

    # ===========================
    #         LOAD FRAMES
    # ===========================
    def GetFramesAction(self, action, folder, frame_count, cell_w, cell_h, frame_delay=5):
        """
        Nạp frame cho 1 action từ thư mục `folder` chứa {0..frame_count-1}.{png|jpg|jpeg|bmp}
        Scale về (cell_w, cell_h). Ném ValueError nếu không nạp được frame nào.
        """
        assert action in self.anims, f"Action '{action}' không hợp lệ"
        base = os.path.normpath(folder)
        frames_r = []
        exts = [".png", ".jpg", ".jpeg", ".bmp"]

        for i in range(frame_count):
            fp = None
            for ext in exts:
                cand = os.path.join(base, f"{i}{ext}")
                if os.path.exists(cand):
                    fp = cand
                    break
            if fp is None:
                # thiếu index này -> bỏ qua (không crash để dễ debug dần)
                print(f"[Army/{action}] Thiếu frame index {i} ở {base} (bỏ qua)")
                continue

            try:
                img = pg.image.load(fp).convert_alpha()
                img = pg.transform.scale(img, (int(cell_w), int(cell_h)))
                frames_r.append(img)
            except Exception as e:
                print(f"[Army/{action}] Không đọc được {fp}: {e} (bỏ qua)")
                continue

        if not frames_r:
            raise ValueError(f"[Army/{action}] Không load được frame nào từ {folder}")

        frames_l = [pg.transform.flip(s, True, False) for s in frames_r]
        self.anims[action]["right"] = frames_r
        self.anims[action]["left"]  = frames_l
        self.anims[action]["delay"] = max(1, int(frame_delay))
        self.frame_idx[action] = 0
        self.frame_tick[action] = 0

    def set_action_delay(self, action, delay):
        assert action in self.anims, f"Action '{action}' không hợp lệ"
        self.anims[action]["delay"] = max(1, int(delay))

    # ===========================
    #         STATE / DRAW
    # ===========================
    def set_state(self, state):
        """Chuyển state và reset tick/frame cho mượt."""
        assert state in ("move", "attack", "dead")
        if self.state != state:
            self.state = state
            self.frame_idx[state] = 0
            self.frame_tick[state] = 0
            if state == "dead":
                self.dead_time = None
                self.dead_finished = False
                self.remove_after_dead = False

    def _get_current_frame_surface(self):
        anim = self.anims.get(self.state)
        if not anim or not anim["right"]:
            return None
        idx = self.frame_idx[self.state] % len(anim["right"])
        return anim["right"][idx] if self.facing_right else anim["left"][idx]

    def _advance_frame(self, loop=True):
        anim = self.anims[self.state]
        delay = anim["delay"]
        self.frame_tick[self.state] += 1
        if self.frame_tick[self.state] >= delay:
            self.frame_tick[self.state] = 0
            if loop:
                self.frame_idx[self.state] = (self.frame_idx[self.state] + 1) % len(anim["right"])
            else:
                if self.frame_idx[self.state] < len(anim["right"]) - 1:
                    self.frame_idx[self.state] += 1

    def _blit_center(self, display, pos_px, cell_w, cell_h, surf):
        fr_w, fr_h = surf.get_size()
        draw_x = int(pos_px[0] + (cell_w - fr_w) // 2)
        draw_y = int(pos_px[1] + (cell_h - fr_h) // 2)
        display.blit(surf, (draw_x, draw_y))

    def _ensure_pixel_pos(self, offset_x, offset_y, cell_w, cell_h):
        """Đảm bảo có pixel_pos để vẽ. Ưu tiên lấy từ path (ô hiện/đầu/cuối)."""
        if self.pixel_pos is not None:
            return
        if self.path:
            idx = max(0, min(self.target_index, len(self.path) - 1))
            r, c = self.path[idx]
            self.pixel_pos = (c * cell_w + offset_x, r * cell_h + offset_y)

    # ===========================
    #        PATH / MOVE
    # ===========================
    def SetPath(self, path, offset_x, offset_y, cell_w, cell_h):
        """Đặt path (list[(row,col)]). Reset pixel_pos theo ô đầu."""
        if path:
            self.path = path
            self.target_index = 1
            r0, c0 = path[0]
            self.pixel_pos = (c0 * cell_w + offset_x, r0 * cell_h + offset_y)
        else:
            self.path = []
            self.target_index = 0
            self.pixel_pos = None

    def Move(self, display, offset_x, offset_y, cell_w, cell_h):
        """Di chuyển theo path, gọi mỗi frame."""
        self.set_state("move")

        if not self.path:
            self._ensure_pixel_pos(offset_x, offset_y, cell_w, cell_h)
            surf = self._get_current_frame_surface()
            if surf:
                self._advance_frame(loop=True)
                self._blit_center(display, self.pixel_pos, cell_w, cell_h, surf)
            return

        if self.target_index >= len(self.path):
            last_r, last_c = self.path[-1]
            self.pixel_pos = (last_c * cell_w + offset_x, last_r * cell_h + offset_y)
            surf = self._get_current_frame_surface()
            if surf:
                self._advance_frame(loop=True)
                self._blit_center(display, self.pixel_pos, cell_w, cell_h, surf)
            return

        tr, tc = self.path[self.target_index]
        target_px = (tc * cell_w + offset_x, tr * cell_h + offset_y)

        if self.pixel_pos is None:
            r0, c0 = self.path[0]
            self.pixel_pos = (c0 * cell_w + offset_x, r0 * cell_h + offset_y)

        dx = target_px[0] - self.pixel_pos[0]
        dy = target_px[1] - self.pixel_pos[1]
        if dx > 0:
            self.facing_right = True
        elif dx < 0:
            self.facing_right = False

        dist = (dx*dx + dy*dy) ** 0.5
        if dist <= self.speed:
            self.pixel_pos = target_px
            self.target_index += 1
        else:
            self.pixel_pos = (
                self.pixel_pos[0] + self.speed * dx / dist,
                self.pixel_pos[1] + self.speed * dy / dist
            )

        surf = self._get_current_frame_surface()
        if surf:
            self._advance_frame(loop=True)
            self._blit_center(display, self.pixel_pos, cell_w, cell_h, surf)

    # ===========================
    #        ATTACK / DEAD
    # ===========================
    def Attack(self, display, target_cell, offset_x, offset_y, cell_w, cell_h, loop=True):
        """Hoạt hoạ tấn công tại chỗ. Gọi mỗi frame."""
        self.set_state("attack")
        self._ensure_pixel_pos(offset_x, offset_y, cell_w, cell_h)
        if self.pixel_pos is None:
            return

        tx = target_cell[1] * cell_w + offset_x
        dx = tx - self.pixel_pos[0]
        if dx > 0:
            self.facing_right = True
        elif dx < 0:
            self.facing_right = False

        surf = self._get_current_frame_surface()
        if not surf:
            return
        self._advance_frame(loop=loop)
        self._blit_center(display, self.pixel_pos, cell_w, cell_h, surf)

    def Dead(self, display, offset_x, offset_y, cell_w, cell_h):
        """
        Phát hoạt ảnh chết (1 vòng, không loop), sau đó giữ frame cuối,
        và sau 3 giây kể từ khi bắt đầu chết thì biến mất hẳn.
        """
        if self.state != "dead":
            self.set_state("dead")  # reset các cờ dead_* bên trong

        self._ensure_pixel_pos(offset_x, offset_y, cell_w, cell_h)
        if self.pixel_pos is None:
            return

        # Ghi thời điểm chết lần đầu
        if self.dead_time is None:
            self.dead_time = pg.time.get_ticks()

        # Tiến frame một lần, không loop
        if not self.dead_finished:
            prev = self.frame_idx["dead"]
            self._advance_frame(loop=False)
            now = self.frame_idx["dead"]
            if now == prev and now == len(self.anims["dead"]["right"]) - 1:
                self.dead_finished = True

        # Nếu đã > 3000ms kể từ lúc chết -> đánh dấu remove và không vẽ nữa
        if self.dead_time and (pg.time.get_ticks() - self.dead_time >= 3000):
            self.remove_after_dead = True
            return

        surf = self._get_current_frame_surface()
        if surf:
            self._blit_center(display, self.pixel_pos, cell_w, cell_h, surf)

    # ===========================
    #      TIỆN ÍCH GAMEPLAY
    # ===========================
    def is_attacking(self):
        return self.state == "attack"

    def is_dead(self):
        return self.state == "dead"

    def is_dead_anim_finished(self):
        return self.state == "dead" and self.dead_finished
