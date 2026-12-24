from time import sleep
from mcpi.minecraft import Minecraft

# 7–9. Сколько жизней у сердца храма? Это наша игровая переменная.
lives = 3
alive = lives > 0
wings = True

# 10, 13–14. Что нужно, чтобы открыть ворота?
def check_lock(mc):
    x, y, z = mc.player.getTilePos()
    block_type = mc.getBlock(x, y, z)        # где находятся ноги
    floor_type = mc.getBlock(x, y - 1, z)    # блок под ногами

    in_water = (block_type == 8) or (block_type == 9)
    on_diamond = floor_type == 57
    unlocked = in_water and on_diamond
    return in_water, on_diamond, unlocked


# 11. Устанавливаем ключ на сухой дорожке и считываем его ID.
def make_key(mc, x, y, z):
    mc.setBlock(x, y, z, 57)
    key_id = mc.getBlock(x, y, z)
    return key_id


# ===== ГОТОВАЯ СЦЕНА. Эту часть можно свернуть в редакторе. =====

AIR, GLASS, BLUE, WOOL = 0, 20, 22, 35
GOLD, IRON, DARK, DIAMOND, LIGHT, WATER = 41, 42, 49, 57, 89, 9
# Длительность пауз. Для репетиции поставьте 0.3 вместо 1.
SPEED = 1

HEART = (
    '..###...###..',
    '.#####.#####.',
    '#############',
    '#############',
    '#############',
    '.###########.',
    '..#########..',
    '...#######...',
    '....#####....',
    '.....###.....',
    '......#......',
)


class Atlantis:
    def __init__(self, mc):
        self.mc = mc
        self.x, self.y, self.z = mc.player.getTilePos()

    def box(self, a, b, c, d, e, f, material, data=0):
        self.mc.setBlocks(self.x+a, self.y+b, self.z+c,
                          self.x+d, self.y+e, self.z+f, material, data)

    def say(self, chat, teacher):
        print(teacher, flush=True)
        self.mc.postToChat(chat)  # латиница для старых версий MCPI

    def heart(self, color, delay=0, shine=False):
        # Каждая непрерывная полоска одного цвета — одна команда.
        for i, row in enumerate(reversed(HEART)):
            h = 10 + i
            start = None
            for j, char in enumerate(row + '.'):
                if char == '#' and start is None:
                    start = j
                if char == '.' and start is not None:
                    self.box(start-6,h,23,j-7,h,23,WOOL,color)
                    start = None
            if delay:
                sleep(delay*SPEED)
        if shine:
            self.box(-4,17,23,-4,18,23,LIGHT)
            self.box(-3,18,23,-3,18,23,LIGHT)
            self.box(0,14,23,0,15,23,LIGHT)
            self.box(-1,15,23,1,15,23,LIGHT)

    def feathers(self, material, delay=0):
        for i in range(11):
            for side in (-1, 1):
                u = side*(7+i)
                top = 15 + i//2
                bottom = 12 + i//2 + i%3
                self.box(u,bottom,21,u,top,21,material)
                self.box(u,top+1,21,u,top+1,21,GOLD)
                self.box(u,bottom-1,21,u,bottom-1,21,LIGHT)
            sleep(delay*SPEED)

    def show(self):
        self.say('Look south (+Z)!', 'Смотрите на юг (+Z). Сначала появится серое сердце.')
        sleep(1.3*SPEED)
        self.heart(7, 0.12)
        self.say('lives = 0  |  alive = False', 'Пробный запуск с нулём жизней. Сердце спит.')
        sleep(1.5*SPEED)
        self.say('lives = %s  |  alive = %s' % (lives, alive),
                 'Жизни = %s. Сердце активно? %s' % (lives, alive))
        if alive:
            self.heart(14, 0.08, True)
            for _ in range(2):
                sleep(0.35*SPEED)
                self.heart(6, shine=True)
                sleep(0.24*SPEED)
                self.heart(14, shine=True)
        self.say('wings = ' + str(wings), 'Крылья включены? ' + str(wings))
        if wings:
            self.feathers(IRON, 0.10)
        else:
            for a, d in ((-17,-7),(7,17)):
                self.box(a,11,21,d,21,21,AIR)
        sleep(0.5*SPEED)

    def temple(self):
        b = self.box
        # Основание и золотая кайма
        b(-14,0,22,14,1,37,BLUE)
        b(-14,1,22,14,1,37,GOLD)
        b(-13,1,23,13,1,36,IRON)
        b(-2,1,22,2,1,32,WOOL,10)
        # Фасад и закрытая решётка
        for h in range(2, 10):
            b(-11,h,24,11,h,25,BLUE)
            if h <= 7:
                b(-3,h,24,3,h,25,DARK)
                for u in (-2,0,2):
                    b(u,h,24,u,h,24,GOLD)
            for u in (-4,4,-8,8):
                b(u,h,23,u,h,23,IRON)
            sleep(0.10*SPEED)
        for h, width, material in ((8,5,GOLD),(9,6,LIGHT)):
            b(-width,h,23,width,h,23,material)
        for u in (-6,6):
            b(u,3,23,u,7,23,DIAMOND)
            b(u,4,23,u,6,23,LIGHT)
        # Парные башни растут синхронно.
        for h in range(2, 11):
            for u in (-11,11):
                m = GOLD if h in (2, 7, 10) else BLUE
                b(u-2,h,22,u+2,h,26,m)
                for k in (-2,2):
                    b(u+k,h,22,u+k,h,22,IRON)
                if h in (4,5,6,8,9):
                    b(u,h,22,u,h,22,LIGHT)
            sleep(0.065*SPEED)
        for u in (-11,11):
            b(u-3,11,22,u+3,11,27,GOLD)
            b(u-2,12,23,u+2,12,26,DIAMOND)
            b(u-1,13,24,u+1,13,25,BLUE)
            b(u,14,24,u,14,24,LIGHT)
        # Зал за воротами. Середина остаётся свободной.
        b(-8,2,28,8,9,34,AIR)
        b(-9,2,36,9,10,36,BLUE)
        for u in (-9,-6,-3,0,3,6,9):
            b(u,2,35,u,9,35,GOLD)
            b(u,10,35,u,10,35,LIGHT)
        for u in (-8,8):
            b(u,2,26,u,9,35,GLASS)
            b(u,10,26,u,10,35,GOLD)
        b(-8,11,26,8,11,36,GLASS)
        for z in (27,30,33):
            b(-8,11,z,8,11,z,LIGHT)

    def lake(self):
        b = self.box
        # Сначала замыкаем бортики и дно. Вся вода глубиной в один блок.
        b(-10,0,10,10,0,21,BLUE)
        for u in (-10,10):
            b(u,1,10,u,1,21,GOLD)
        b(-10,1,9,10,1,9,IRON)
        for u in (-6,0,6):
            b(u,0,10,u,0,21,LIGHT)
        for u in (-3,3):
            b(u,2,10,u,2,21,AIR)
        b(-9,1,10,9,1,21,WATER)
        # Два бассейна и две ступеньки от точки старта
        b(-8,0,1,8,0,9,BLUE)
        b(-8,1,4,8,1,9,IRON)
        b(-1,0,1,1,0,3,IRON)
        for u in (-1,1):
            b(u,0,1,u,0,3,LIGHT)
        for u, m in ((-4,GOLD),(4,DIAMOND)):
            b(u-2,0,5,u+2,0,8,m)
            b(u-2,1,5,u+2,1,8,WATER)
            b(u-2,1,4,u+2,1,4,m)
            b(u-2,1,9,u+2,1,9,m)
            side = -8 if u < 0 else 8
            b(side,2,5,side,4,5,m)
            b(side,5,5,side,5,5,LIGHT)
        key = make_key(self.mc, self.x, self.y, self.z+3)
        self.say('setBlock -> getBlock: ID = ' + str(key),
                 'Установили блок на дорожке, прочитали его ID = ' + str(key))
        if key != 57:
            raise RuntimeError('На дорожке ожидался ID 57. Проверьте права на строительство и ID блоков.')
        # Два индикатора на дальнем берегу.
        for u in (-5,5):
            b(u,2,21,u,3,21,BLUE)
        self.lamps(False, False)

    def lamps(self, wet, diamond):
        # Со стороны старта +X слева. Золотой пост справа показывает воду.
        for u, value in ((-5,wet),(5,diamond)):
            self.box(u-1,4,21,u+1,5,21,WOOL,5 if value else 14)

    def wait_for_key(self):
        self.say('Try dry diamond, gold pool, diamond pool!',
                 'Пройдите три проверки. Сухой алмаз, золотой бассейн, алмазный бассейн.')
        previous = None
        while True:
            state = check_lock(self.mc)
            wet, diamond, unlocked = state
            if state != previous:
                self.lamps(wet, diamond)
                self.say('Water: %s | Diamond: %s | Open: %s' % state,
                         'В воде? %s   На алмазе? %s   Открыто? %s' % state)
                previous = state
            if unlocked:
                return
            sleep(0.20)

    def reward(self):
        b = self.box
        self.say('OPEN! Follow the bridge!', 'Замок открыт! По мосту прямо в сокровищницу.')
        self.heart(5, 0.06, True)
        if wings:
            self.feathers(DIAMOND, 0.055)
        # Дорога прокладывается от игрока к воротам.
        for z in range(10,22):
            b(-2,1,z,2,1,z,DIAMOND)
            b(0,1,z,0,1,z,LIGHT)
            for u in (-3,3):
                b(u,1,z,u,1,z,GOLD)
                if z%3 == 1:
                    b(u,2,z,u,2,z,LIGHT)
            sleep(0.135*SPEED)
        # Решётка поднимается снизу вверх.
        for h in range(2,8):
            b(-3,h,24,3,h,25,AIR)
            sleep(0.19*SPEED)
        # Слитки и парящий гранёный кристалл.
        for i in range(4):
            for u in (-5,5):
                r = 3-i
                b(u-r,2+i,31-r,u+r,2+i,31+r,GOLD)
            sleep(0.13*SPEED)
        b(-1,2,30,1,2,32,BLUE)
        b(0,3,31,0,3,31,LIGHT)
        for h, r in enumerate((0,1,2,1,0), start=5):
            for dx in range(-r,r+1):
                dz = r-abs(dx)
                b(dx,h,31-dz,dx,h,31+dz,DIAMOND)
            b(0,h,31-r,0,h,31-r,LIGHT if h in (6,8) else DIAMOND)
            sleep(0.16*SPEED)
        self.say('Atlantis unlocked!', 'Атлантида открыта! Найдите парящий кристалл за воротами.')

    def run(self):
        self.show()
        self.temple()
        self.lake()
        self.wait_for_key()
        self.reward()


if __name__ == '__main__':
    try:
        Atlantis(Minecraft.create()).run()
    except KeyboardInterrupt:
        print('Датчик остановлен. Постройка осталась в мире.')
    except OSError as error:
        print('Проверьте, что мир открыт и сервер MCPI доступен.', error)
