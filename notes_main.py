import pygame

pygame.init()

W, H = 800, 600

display = pygame.display.set_mode((W, H))

class Crosshair:
    def __init__(self):
        self.sprite = pygame.Surface([80, 80])
        self.sprite.fill('red')
        self.hitbox = self.sprite.get_rect()

    def draw(self):
        display.blit(self.sprite, self.hitbox)

    def move(self):
        self.hitbox.center = pygame.mouse.get_pos()

crosshair = Crosshair()

class Target:
    def __init__(self):
        ...

    def ???():
        ...

    def ???():
        ...

def main():
    while True:
        # 1) Считывание ввода
        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                return
        # -------------------
        # 2) Обновление состояния игры
        crosshair.move()
        # -------------------
        # 3) Отрисовка обновленного состояния
        display.fill('black')
        crosshair.draw()
        pygame.display.update()
        pygame.time.delay(1000 // 60)
        # -------------------

main()
