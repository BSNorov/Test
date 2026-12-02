import pygame as pg
import pygame_menu
import random

pg.init()
W, H = 480, 640
display = pg.display.set_mode((W, H))

GRAVITY = 1
JUMP = -30
PLATFORM_WIDTH = 105
MIN_GAP = 90
MAX_GAP = 180

score = 0
font_name = pg.font.match_font("Comic Sans", True, False)
font = pg.font.Font(font_name, 36)


def draw_text(text: str, x, y):
    score_text = font.render(text, True, (0, 0, 0))
    display.blit(score_text, (x, y))

class Sprite(pg.sprite.Sprite):
    def __init__(self, x, y, image_path):
        super().__init__()
        self.image = pg.image.load(image_path)
        self.rect = self.image.get_rect(center=(x, y))
        self.dead = False

    def update(self):
        super().update()

    def draw(self):
        display.blit(self.image, self.rect)

    def kill(self):
        self.dead = True
        super().kill()

class Player(Sprite):
    def __init__(self):
        super().__init__(W // 2, H // 2, 'img/doodle_left.png')
        self.image_left = self.image
        self.image_right = pg.transform.flip(self.image, True, False)
        self.speed = 0

    def update(self):
        if self.dead:
            return
        keys = pg.key.get_pressed()
        if keys[pg.K_LEFT]:
            self.rect.x -= 5
            self.image = self.image_left
        if keys[pg.K_RIGHT]:
            self.rect.x += 5
            self.image = self.image_right

        if self.rect.left > W:
            self.rect.left = 0
        if self.rect.right < 0:
            self.rect.right = W

        self.speed += GRAVITY
        self.rect.y += self.speed
        if self.rect.y > H:
            self.kill()

    def draw(self):
        if self.dead:
            draw_text('Game Over', W // 2 - 30, H // 2 - 10)
        else:
            display.blit(self.image, self.rect)

class BasePlatform(Sprite):
    def on_collision(self, player):
        player.speed = JUMP

    def update(self):
        if self.rect.top > H:
            self.kill()

    def attach_bonus(self):
        if random.randint(0, 100) > 9:
            Bonus = random.choice([Spring])
            obj = Bonus(self)
            platforms.add(obj)

class NormalPlatform(BasePlatform):
    def __init__(self, x, y):
        super().__init__(x, y, 'img/green.png')

class SpringPlatform(BasePlatform):
    def __init__(self, x, y):
        super().__init__(x, y, 'img/purple.png')

class BreakablePlatform(BasePlatform):
    def __init__(self, x, y):
        super().__init__(x, y, 'img/red.png')

class MovingPlatform(BasePlatform):
    def __init__(self, x, y):
        super().__init__(x, y, 'img/blue.png')

platforms = pg.sprite.Group()

def spawn_platform():
    platform = platforms.sprites()[-1]
    y = platform.rect.y - random.randint(MIN_GAP, MAX_GAP)
    x = random.randint(0, W - PLATFORM_WIDTH)
    types = [
        MovingPlatform, BreakablePlatform, SpringPlatform,
        NormalPlatform
    ]
    Plat = random.choice(types)
    platform = Plat(x, y)
    platform.attach_bonus()
    platforms.add(platform)

doodle = Player()

platform = NormalPlatform(W // 2 - PLATFORM_WIDTH // 2, H - 50)
platforms.add(platform)

def is_top_collision(player: Player, platform: BasePlatform):
    if player.rect.colliderect(platform.rect):
        if player.speed > 0:
            if player.rect.bottom < platform.rect.bottom:
                platform.on_collision(player)

class BaseBonus(Sprite):
    def __init__(self, image_path, plat: 'BasePlatform'):
        img = pg.image.load(image_path)
        w = img.get_width()
        h = img.get_height()
        rect = plat.rect
        x = random.randint(rect.left + w // 2, rect.right - w // 2)
        y = rect.top - h // 2
        super().__init__(x, y, image_path)
        self.platform = plat
        self.dx = self.rect.x - self.platform.rect.x

    def on_collision(self, player):
        global score
        score += 1000
        self.kill()

    def update(self):
        self.rect.x = self.platform.rect.x + self.dx
        if self.platform.dead:
            self.kill()

class Spring(BaseBonus):
    def __init__(self, plat):
        super().__init__('img/spring.png', plat)

    def on_collision(self, player):
        player.speed = -50
        self.image = pg.image.load('img/spring_1.png')

class BaseEnemy(Sprite):
    def update(self):
        if self.rect.y > H:
            self.kill()

    def on_collision(self, player):
        player.kill()

class Hole(BaseEnemy):
    def __init__(self, x, y):
        super().__init__(x, y, 'img/enemy_hole.png')

enemies = pg.sprite.Group()

def spawn_enemy(delay):
    if delay > 5000:
        delay = 0
        Enemy = random.choice([Hole])
        x  = random.randint(0, W - 80)
        e = Enemy(x, -50)
        enemies.add(e)
    return delay

def main():
    passed_time = 0

    hit_enemy = pg.sprite.spritecollide(doodle, enemies, True)
    if hit_enemy:
        doodle.kill()

    while True:
        # 1
        for e in pg.event.get():
            if e.type == pg.QUIT:
                return

        # 2
        doodle.update()
        enemies.update()
        platforms.update()
        if len(platforms) < 25:
            spawn_platform()
        pg.sprite.spritecollide(doodle, platforms, False, collided=is_top_collision)
        hit_enemy = pg.sprite.spritecollide(doodle, enemies, False)
        if hit_enemy:
            doodle.kill()
        if doodle.speed < 0 and doodle.rect.bottom < H / 2:
            doodle.rect.y -= doodle.speed
            global score
            score += 1
            for platform in platforms:
                platform.rect.y -= doodle.speed
            for e in enemies:
                e.rect.y -= doodle.speed

        passed_time = spawn_enemy(passed_time)

        # 3
        display.fill('white')
        platforms.draw(display)
        enemies.draw(display)
        doodle.draw()
        draw_text(f"Score: {score}", 0, 0)
        pg.display.update()
        passed_time += pg.time.delay(1000 // 60)

def show_end_screen():
    end_menu = pygame_menu.menu.Menu('Игра окончена', 300, 400, theme=pygame_menu.themes.THEME_BLUE)
    end_menu.add.label(f'Всего очков: {score}', font_size=30)
    end_menu.add.button('Заново', main)
    end_menu.add.button('Выйти', pygame_menu.events.EXIT)
    end_menu.mainloop(display)

def show_start_screen():
    menu = pygame_menu.Menu('Doodle Jump', 300, 400, theme=pygame_menu.themes.THEME_BLUE)
    menu.add.button("Начать", main)
    menu.add.button('Выйти', pygame_menu.events.EXIT)
    menu.mainloop(display)


if __name__ == '__main__':
    show_start_screen()
