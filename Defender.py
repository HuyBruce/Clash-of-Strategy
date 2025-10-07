import os
import pygame
import math
from Bullet import *
from ValueSetting import *
from collections import deque
class Defender:
    def __init__(self, hp, damage, atk_interval, pos, bullet_folder, bullet_size=(40, 40)):
        self.hp = hp
        self.max_hp = hp
        self.damage = damage
        self.atk_interval = atk_interval  # thời gian giữa các lần bắn (ms)
        self.pos = pos  # (row, col)
        self.pixel_pos = None

        # vùng tấn công
        self.area = []
        self.alive = True

        # bullet setup
        self.bullet_folder = bullet_folder
        self.bullet_size = bullet_size
        self.bullets = []

        # time control
        self.last_attack_time = 0

        # animation / images
        self.frame = None
        self.top_img = None
        self.bottom_img = None

    # ========== LOAD DATA ==========
    def LoadBulletFrames(self):
        """Load sẵn khung hình cho viên đạn"""
        return Bullet(self.bullet_folder, (0,0), (0,0), 0, self.bullet_size).frames

    def LoadAtkArea(self, center, radius=3):
        """Xác định vùng phòng thủ bằng BFS, gồm các ô lân cận trong phạm vi radius"""
        self.area.clear()
        visited = set()
        queue = deque([(center[0], center[1], 0)])  # (x, y, khoảng cách)
        visited.add(center)

        while queue:
            x, y, dist = queue.popleft()
            if dist > radius:
                continue

            # Thêm ô hiện tại vào vùng
            self.area.append((x, y))

            # Duyệt 8 hướng xung quanh
            for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1),
                        (-1, -1), (-1, 1), (1, -1), (1, 1)]:
                nx, ny = x + dx, y + dy
                if (nx, ny) not in visited:
                    visited.add((nx, ny))
                    queue.append((nx, ny, dist + 1))

       
                        
    def SetImages(self, top_img, bottom_img):
        """Gán ảnh cho tháp"""
        self.top_img = top_img
        self.bottom_img = bottom_img

    # ========== LOGIC ==========
    def TakeDamage(self, amount):
        """Giảm máu khi bị tấn công"""
        if not self.alive:
            return
        self.hp -= max(0, amount)
        if self.hp <= 0:
            self.hp = 0
            self.alive = False

    def CanAttack(self):
        """Kiểm tra có thể bắn được chưa"""
        current_time = pygame.time.get_ticks()
        return (current_time - self.last_attack_time) >= self.atk_interval

    def Attack(self, target_pos):
        """Bắn đạn về phía mục tiêu"""
        if not self.alive or not self.CanAttack():
            return
        self.last_attack_time = pygame.time.get_ticks()
        
        bullet = Bullet(self.bullet_folder, self.pixel_pos, target_pos, speed=7, size=self.bullet_size)
        self.bullets.append(bullet)

    def UpdateBullets(self, display):
        """Cập nhật và vẽ đạn"""
        for bullet in self.bullets[:]:
            bullet.Update(display)
            if not bullet.alive:
                self.bullets.remove(bullet)

    def DetectAndAttack(self, army_list, cell_w, cell_h):
        """Phát hiện lính trong vùng và tấn công"""
        if not self.alive:
            return

        for army in army_list:
            if not army.die:
                army_cell = army.GetCell(cell_w, cell_h, MARGIN_X, MARGIN_Y)
                print(army_cell)
                print(self.area)
                print(army_cell in self.area)
                if army_cell in self.area and self.CanAttack():                
                    self.Attack(army.pixel_pos)
                    break  # chỉ bắn 1 mục tiêu mỗi lần

    # ========== DRAW ==========
    def DrawSelf(self, display, offset_x, offset_y, cell_w, cell_h):
        if not self.alive:
            return

        px = self.pos[1] * cell_w + offset_x
        py = self.pos[0] * cell_h + offset_y
        self.pixel_pos = (px + cell_w // 2, py + cell_h // 2)

        if self.bottom_img:
            display.blit(self.bottom_img, (px, py))
        if self.top_img:
            display.blit(self.top_img, (px, py - cell_h // 2))

        self.DrawHPBar(display, px, py, cell_w, cell_h)
        self.UpdateBullets(display)

    def DrawHPBar(self, display, px, py, cell_w, cell_h):
        """Vẽ thanh HP nhỏ trên đầu trụ"""
        if self.max_hp <= 0 or not self.alive:
            return

        bar_width = cell_w * 0.6
        bar_height = 6
        bar_x = int(px + (cell_w - bar_width) // 2)
        bar_y = int(py - 8)

        hp_ratio = max(0, self.hp / self.max_hp)

        pygame.draw.rect(display, (0, 0, 0), (bar_x - 1, bar_y - 1, bar_width + 2, bar_height + 2))
        pygame.draw.rect(display, (200, 0, 0), (bar_x, bar_y, bar_width, bar_height))
        pygame.draw.rect(display, (0, 200, 0), (bar_x, bar_y, bar_width * hp_ratio, bar_height))
