import pygame

# 模拟 iPhone 17 Pro Max 尺寸
SCREEN_WIDTH = 460
SCREEN_HEIGHT = 990
GAME_DURATION = 30
POINTS_PER_HIT = 5
PENALTY_POINTS = 5
FPS = 60

# 颜色
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)        # 错误提示红
BLOOD_RED = (200, 0, 0)  # 喷溅血液红
BLUE = (50, 50, 255)
GREEN = (50, 200, 50)
SKY_BLUE = (135, 206, 250)
GRASS_GREEN = (144, 238, 144)
BROWN = (139, 94, 60)      # 图片中老鼠的主体棕色
LIGHT_BROWN = (210, 180, 140) # 腹部和头部的浅色部分
PINK = (255, 192, 203)    # 尾巴和耳朵内侧
YELLOW = (255, 255, 0)
GRAY = (128, 128, 128)
GOLD = (255, 215, 0)

USER_DATA_FILE = "game_data.json"