import os
import pygame
import math
from Bullet import *
from ValueSetting import *
from collections import deque
from LogicInLoop import *
class Defender:
    def __init__(self, hp, damage, atk_interval, pos, bullet_folder, bullet_size=(40, 40)):
        self.hp = hp
        self.max_hp = hp
        self.damage = damage
        self.atk_interval = atk_interval  
        self.pos = pos  
        self.pixel_pos = None

        self.area = []
        self.alive = True

        self.bullet_folder = bullet_folder
        self.bullet_size = bullet_size
        self.bullets = []

        self.last_attack_time = 0

        self.frame = None
        self.top_img = None
        self.bottom_img = None

    def LoadBulletFrames(self):
        return Bullet(self.bullet_folder, (0,0), (0,0), 0, self.bullet_size).frames

    def LoadAtkArea(self, center, radius=3):
        self.area.clear()
        visited = set()
        queue = deque([(center[0], center[1], 0)])  
        visited.add(center)

        while queue:
            x, y, dist = queue.popleft()
            if dist > radius:
                continue

            self.area.append((x, y))
            for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1),
                        (-1, -1), (-1, 1), (1, -1), (1, 1)]:
                nx, ny = x + dx, y + dy
                if (nx, ny) not in visited:
                    visited.add((nx, ny))
                    queue.append((nx, ny, dist + 1))

       
                        
    def SetImages(self, top_img, bottom_img):
        self.top_img = top_img
        self.bottom_img = bottom_img

    def TakeDamage(self, amount):
        if not self.alive:
            return
        self.hp -= max(0, amount)
        if self.hp <= 0:
            self.hp = 0
            self.alive = False

    def CanAttack(self):
        current_time = pygame.time.get_ticks()
        return (current_time - self.last_attack_time) >= self.atk_interval

    def Attack(self, army):
        if not self.alive or not self.CanAttack():
            return
        self.last_attack_time = pygame.time.get_ticks()
        
        bullet = Bullet(self.bullet_folder, self.pixel_pos, army.pixel_pos, speed=7, size=self.bullet_size)
        army.hp -= self.damage
        stats[army.type_name]["damage_taken"] += self.damage
        self.bullets.append(bullet)

    def UpdateBullets(self, display):
        for bullet in self.bullets[:]:
            bullet.Update(display)
            if not bullet.alive:
                self.bullets.remove(bullet)

    def DetectAndAttack(self, army_list, cell_w, cell_h):
        if not self.alive:
            return
        alive_armies = [a for a in army_list if not a.die and a.hp > 0]
        if not alive_armies:
            return

        for army in alive_armies:
            army_cell = army.GetCell(cell_w, cell_h, MARGIN_X, MARGIN_Y)
            if army.die:
                self.bullets = set()
                return
            if army_cell in self.area:
                if self.CanAttack():
                    self.Attack(army)
                break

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
    def Die(self):
        self.alive = False
        if self.pos in defender1:
            defender1.remove(self.pos)
        elif self.pos in defender2:
            defender2.remove(self.pos)
        elif self.pos in defender3:
            defender3.remove(self.pos)