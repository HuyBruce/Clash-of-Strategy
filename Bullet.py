import pygame
import os
import math

class Bullet:
    def __init__(self, folder_path, start_pos, target_pos, speed=6, size=(40, 40)):
        """
        folder_path: đường dẫn chứa frame ảnh đạn (1_0.png ... 1_59.png)
        start_pos: (x, y) pixel vị trí bắn ra
        target_pos: (x, y) pixel mục tiêu
        """
        self.frames = self.load_frames(folder_path, size)
        self.current_frame = 0
        self.frame_tick = 0
        self.frame_delay = 3

        self.pos = list(start_pos)
        self.target = target_pos
        self.speed = speed
        self.alive = True

        # Tính hướng bay
        dx = self.target[0] - self.pos[0]
        dy = self.target[1] - self.pos[1]
        dist = math.hypot(dx, dy)
        if dist == 0:
            self.direction = (0, 0)
        else:
            self.direction = (dx / dist, dy / dist)

    # =====================================
    # LOAD FRAME
    # =====================================
    def load_frames(self, folder_path, size):
        """Đọc toàn bộ frame ảnh trong thư mục"""
        frames = []
        folder_path = os.path.normpath(folder_path)
        for i in range(60):  # mặc định 60 frame
            file_path = os.path.join(folder_path, f"1_{i}.png")
            if not os.path.exists(file_path):
                continue
            img = pygame.image.load(file_path).convert_alpha()
            img = pygame.transform.scale(img, size)
            frames.append(img)
        if not frames:
            raise ValueError(f"[Bullet] Không tìm thấy frame trong {folder_path}")
        return frames

    # =====================================
    # UPDATE & DRAW
    # =====================================
    def move(self):
        """Di chuyển viên đạn theo vector hướng"""
        if not self.alive:
            return
        self.pos[0] += self.direction[0] * self.speed
        self.pos[1] += self.direction[1] * self.speed

        # Nếu đến gần mục tiêu thì biến mất
        if math.hypot(self.target[0] - self.pos[0], self.target[1] - self.pos[1]) < self.speed:
            self.alive = False

    def animate(self):
        """Chạy animation của viên đạn"""
        if not self.frames:
            return
        self.frame_tick += 1
        if self.frame_tick >= self.frame_delay:
            self.frame_tick = 0
            self.current_frame = (self.current_frame + 1) % len(self.frames)

    def draw(self, display):
        """Vẽ frame hiện tại"""
        if not self.alive or not self.frames:
            return
        frame = self.frames[self.current_frame]
        rect = frame.get_rect(center=(int(self.pos[0]), int(self.pos[1])))
        display.blit(frame, rect)

    def Update(self, display):
        """Cập nhật toàn bộ hành vi (di chuyển + hoạt ảnh + vẽ)"""
        if not self.alive:
            return
        self.move()
        self.animate()
        self.draw(display)
