# sprites.py
import pygame
import random
import math
from config import *


class Particle:
    def __init__(self, x, y, color):
        """构造函数：接收位置和颜色"""
        self.x, self.y = x, y
        self.color = color
        self.vx, self.vy = random.uniform(-5, 5), random.uniform(-5, 5)
        self.lifetime = 20

    def update(self):
        self.x += self.vx
        self.y += self.vy
        self.vy += 0.1  # 重力感
        self.lifetime -= 1

    def draw(self, screen):
        if self.lifetime > 0:
            pygame.draw.circle(screen, self.color, (int(self.x), int(self.y)), 3)


class Mouse:
    def __init__(self):
        self.base_width, self.base_height = 60, 35
        self.base_speed = 4.5
        self.anim_timer = 0
        self.reset()

    def reset(self):
        self.direction = random.choice(['L2R', 'R2L'])
        self.x = -80 if self.direction == 'L2R' else SCREEN_WIDTH + 80
        self.y = random.randint(220, 480)

    def move(self, score):
        speed = self.base_speed + (score // 20) * 1.5
        self.x += speed if self.direction == 'L2R' else -speed
        if self.x > SCREEN_WIDTH + 120 or self.x < -120: self.reset()
        self.anim_timer += 0.25

    def draw(self, screen):
        """绘制更贴近附件图片的老鼠形象"""
        stretch = math.sin(self.anim_timer) * 7
        curr_w, curr_h = self.base_width + stretch, self.base_height - stretch
        head_off = 25 if self.direction == 'L2R' else -25

        # 1. 尾巴 (粉色)
        pygame.draw.line(screen, PINK, (self.x, self.y), (self.x - head_off * 1.8, self.y + 5), 2)
        # 2. 身体 (棕色)
        pygame.draw.ellipse(screen, BROWN, (self.x - curr_w // 2, self.y - curr_h // 2, curr_w, curr_h))
        # 3. 头部与大耳朵 (写实特征)
        head_x = self.x + head_off
        pygame.draw.circle(screen, BROWN, (int(head_x), int(self.y - 5)), 15)
        pygame.draw.circle(screen, PINK, (int(head_x - head_off * 0.3), int(self.y - 15)), 8)  # 耳朵
        # 4. 眼睛
        eye_x = head_x + (8 if self.direction == 'L2R' else -8)
        pygame.draw.circle(screen, BLACK, (int(eye_x), int(self.y - 8)), 3)