import pygame
import sys
from config import *
import utils
from sprites import Mouse, Particle


class Game:
    def __init__(self):
        pygame.init()
        pygame.mixer.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("KillMouse Pro Max")
        pygame.key.start_text_input()

        self.clock = pygame.time.Clock()
        self.font = utils.get_font(20)
        self.mid_font = utils.get_font(28)
        self.large_font = utils.get_font(40)
        self.hit_sound = utils.create_hit_sound()

        self.users = utils.load_data(USER_DATA_FILE)
        self.state = 'AUTH'
        self.input_text = ""
        self.message = "请输入 4-8 位用户名"
        self.current_user = None

        # 界面按钮
        self.login_btn = pygame.Rect(SCREEN_WIDTH // 2 - 170, 480, 160, 60)
        self.reg_btn = pygame.Rect(SCREEN_WIDTH // 2 + 10, 480, 160, 60)
        self.fire_btn = pygame.Rect(SCREEN_WIDTH // 2 - 120, 820, 240, 90)
        self.retry_btn = pygame.Rect(SCREEN_WIDTH // 2 - 150, 910, 140, 50)
        self.logout_btn = pygame.Rect(SCREEN_WIDTH // 2 + 10, 910, 140, 50)

        self.mouse = Mouse()
        self.particles = []
        self.score = 0
        self.timer = 0
        self.flash_timer = 0

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                utils.save_data(USER_DATA_FILE, self.users)
                pygame.quit();
                sys.exit()

            if self.state == 'AUTH':
                if event.type == pygame.TEXTINPUT:
                    if len(self.input_text) < 8: self.input_text += event.text
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_BACKSPACE: self.input_text = self.input_text[:-1]
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if self.login_btn.collidepoint(event.pos): self.do_auth('login')
                    if self.reg_btn.collidepoint(event.pos): self.do_auth('reg')

            elif self.state == 'MENU':
                if event.type == pygame.MOUSEBUTTONDOWN: self.start_game()

            elif self.state == 'PLAYING':
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if self.fire_btn.collidepoint(event.pos): self.shoot()

            elif self.state == 'GAMEOVER':
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if self.retry_btn.collidepoint(event.pos):
                        self.state = 'MENU'
                    elif self.logout_btn.collidepoint(event.pos):
                        self.current_user = None;
                        self.input_text = "";
                        self.state = 'AUTH'

    def do_auth(self, mode):
        name = self.input_text.strip()
        if not utils.validate_name(name):
            self.message = "错误: 名字需4-8位字母数字";
            return

        if mode == 'reg':
            if name in self.users:
                self.message = "用户已存在"
            else:
                self.users[name] = 0
                utils.save_data(USER_DATA_FILE, self.users)
                self.message = "注册成功！可直接登录"
        else:
            if name in self.users:
                self.current_user = name; self.state = 'MENU'
            else:
                self.message = "用户不存在"

    def start_game(self):
        self.score = 0
        self.timer = GAME_DURATION * FPS  # 初始化 30 秒对应的总帧数
        self.mouse.reset()
        self.state = 'PLAYING'

    def shoot(self):
        """击中逻辑：生成红色血液粒子 """
        if abs(self.mouse.x - SCREEN_WIDTH // 2) <= 80:
            self.hit_sound.play()
            self.score += POINTS_PER_HIT
            # 将颜色改为 RED (200, 0, 0)
            for _ in range(15):
                self.particles.append(Particle(self.mouse.x, self.mouse.y, RED))
            self.mouse.reset()
        else:
            self.score = max(0, self.score - PENALTY_POINTS)
            self.flash_timer = 5

    def draw(self):
        self.screen.fill(GRASS_GREEN)
        pygame.draw.rect(self.screen, SKY_BLUE, (0, 0, SCREEN_WIDTH, 140))

        if self.state == 'AUTH':
            self.draw_auth()
        elif self.state == 'MENU':
            self.draw_text("READY?", self.large_font, BLUE, 450)
            self.draw_text(f"Player: {self.current_user}", self.mid_font, BLACK, 520)
        elif self.state == 'PLAYING':
            self.draw_play()
        elif self.state == 'GAMEOVER':
            self.draw_game_over()
        pygame.display.flip()

    def draw_auth(self):
        self.draw_text("Kill Mouse", self.large_font, BLACK, 220)
        box = pygame.Rect(SCREEN_WIDTH // 2 - 150, 380, 300, 60)
        pygame.draw.rect(self.screen, WHITE, box, border_radius=10)
        pygame.draw.rect(self.screen, BLACK, box, 2, border_radius=10)

        # 实时打字效果
        cursor = "|" if (pygame.time.get_ticks() // 500) % 2 else ""
        txt = self.mid_font.render(self.input_text + cursor, True, BLUE)
        self.screen.blit(txt, (box.x + 15, box.y + 15))

        for btn, label, col in [(self.login_btn, "登录", GREEN), (self.reg_btn, "注册", BLUE)]:
            pygame.draw.rect(self.screen, col, btn, border_radius=15)
            l_surf = self.mid_font.render(label, True, WHITE)
            self.screen.blit(l_surf, (btn.centerx - l_surf.get_width() // 2, btn.centery - l_surf.get_height() // 2))

    def draw_play(self):
        """在界面渲染倒计时 """
        # 背景和判定区绘制...
        pygame.draw.rect(self.screen, (255, 255, 220), (SCREEN_WIDTH // 2 - 80, 120, 160, 870))
        self.mouse.draw(self.screen)
        for p in self.particles:
            p.update()
            p.draw(self.screen)

        # 渲染 FIRE 按钮
        pygame.draw.rect(self.screen, RED, self.fire_btn, border_radius=20)
        self.draw_text("FIRE!", self.mid_font, WHITE, 865, raw_y=True)

        # UI 信息：分数和倒计时
        self.screen.blit(self.mid_font.render(f"Score: {self.score}", True, BLACK), (20, 50))

        # 计算剩余秒数并显示在右上角
        remaining_seconds = max(0, self.timer // FPS)
        timer_color = RED if remaining_seconds < 5 else BLACK  # 最后5秒变红提醒
        timer_surf = self.large_font.render(f"{remaining_seconds}", True, timer_color)
        self.screen.blit(timer_surf, (SCREEN_WIDTH - 70, 30))

    def draw_game_over(self):
        self.draw_text("TIME UP!", self.large_font, RED, 150)
        self.draw_text(f"Score: {self.score}", self.mid_font, BLACK, 220)
        # 排行榜排序逻辑
        sorted_users = sorted(self.users.items(), key=lambda x: x[1], reverse=True)[:5]
        for i, (name, hi) in enumerate(sorted_users):
            self.draw_text(f"{i + 1}. {name}: {hi}", self.font, BLACK, 350 + i * 40)
        for btn, label, col in [(self.retry_btn, "AGAIN", GREEN), (self.logout_btn, "EXIT", GRAY)]:
            pygame.draw.rect(self.screen, col, btn, border_radius=10)
            l_surf = self.font.render(label, True, WHITE)
            self.screen.blit(l_surf, (btn.centerx - l_surf.get_width() // 2, btn.centery - l_surf.get_height() // 2))

    def draw_text(self, text, font, color, y, raw_y=False):
        surf = font.render(text, True, color)
        rect = surf.get_rect(center=(SCREEN_WIDTH // 2, y if not raw_y else y + surf.get_height() // 2))
        self.screen.blit(surf, rect)

    def update(self):
        if self.state == 'PLAYING':
            self.timer -= 1;
            self.mouse.move(self.score)
            if self.timer <= 0:
                self.state = 'GAMEOVER'
                # 仅覆盖最高分
                if self.score > self.users.get(self.current_user, 0):
                    self.users[self.current_user] = self.score
                    utils.save_data(USER_DATA_FILE, self.users)
        if self.flash_timer > 0: self.flash_timer -= 1

    def run(self):
        while True:
            self.handle_events();
            self.update();
            self.draw()
            self.clock.tick(FPS)


if __name__ == '__main__':
    Game().run()