import pygame
import os
import math

class Bullet:
    def __init__(self, folder_path, start_pos, target_pos, speed=6, size=(100, 100)):
        self.frames = self.load_frames(folder_path, size)
        self.current_frame = 0
        self.frame_tick = 0
        self.frame_delay = 3

        self.pos = list(start_pos)
        self.target = target_pos
        self.speed = speed
        self.alive = True

        dx = self.target[0] - self.pos[0]
        dy = self.target[1] - self.pos[1]
        dist = math.hypot(dx, dy)
        if dist == 0:
            self.direction = (0, 0)
        else:
            self.direction = (dx / dist, dy / dist)

    def load_frames(self, folder_path, size):
        frames = []
        folder_path = os.path.normpath(folder_path)
        for i in range(60):  
            file_path = os.path.join(folder_path, f"1_{i}.png")
            if not os.path.exists(file_path):
                continue
            img = pygame.image.load(file_path).convert_alpha()
            img = pygame.transform.scale(img, size)
            frames.append(img)
        if not frames:
            raise ValueError(f"[Bullet] Không tìm thấy frame trong {folder_path}")
        return frames

    def move(self):
        if not self.alive:
            return
        self.pos[0] += self.direction[0] * self.speed
        self.pos[1] += self.direction[1] * self.speed

        if math.hypot(self.target[0] - self.pos[0], self.target[1] - self.pos[1]) < self.speed:
            self.alive = False

    def animate(self):
        if not self.frames:
            return
        self.frame_tick += 1
        if self.frame_tick >= self.frame_delay:
            self.frame_tick = 0
            self.current_frame = (self.current_frame + 1) % len(self.frames)

    def draw(self, display):
        if not self.alive or not self.frames:
            return
        frame = self.frames[self.current_frame]
        rect = frame.get_rect(center=(int(self.pos[0]), int(self.pos[1])))
        display.blit(frame, rect)

    def Update(self, display):
        if not self.alive:
            return
        self.move()
        self.animate()
        self.draw(display)
