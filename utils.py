import pygame
import math
import array
import json
import os
import re

import pygame
import math
import array
import random


def create_hit_sound():
    """合成更拟人的‘啊——’凄惨叫声"""
    sample_rate = 44100
    duration = 0.4  # 惨叫时间稍微拉长一点
    n_samples = int(sample_rate * duration)
    buf = array.array('h', [0] * n_samples)

    for i in range(n_samples):
        t = i / sample_rate
        # 1. 基频：从 700Hz 快速降到 200Hz (模拟‘啊’的下沉音调)
        freq = 700 * math.exp(-5 * t) + 200

        # 2. 泛音：增加声音的厚度
        vibrato = math.sin(2 * math.pi * freq * t)
        overtone = 0.5 * math.sin(2 * math.pi * freq * 2 * t)

        # 3. 噪声：加入随机扰动，模拟嗓音的沙哑和撕裂感
        noise = random.uniform(-0.2, 0.2)

        # 4. 包络：开头爆发，后面迅速衰减
        envelope = math.exp(-4 * t)

        # 合成最终采样
        sample = (vibrato + overtone + noise) * envelope
        buf[i] = int(sample * 12000)  # 振幅控制

    return pygame.mixer.Sound(buffer=buf)

def get_font(size):
    fonts = ['simhei', 'microsoftyahei', 'arial']
    for f in fonts:
        try: return pygame.font.SysFont(f, size)
        except: continue
    return pygame.font.Font(None, size)

def load_data(file):
    if os.path.exists(file):
        with open(file, 'r') as f: return json.load(f)
    return {}

def save_data(file, data):
    with open(file, 'w') as f: json.dump(data, f)

def validate_name(name):
    return re.match(r'^[a-zA-Z0-9]{4,8}$', name)