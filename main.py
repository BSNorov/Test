from mcpi.minecraft import Minecraft
from time import sleep

mc = Minecraft.create()
x, y, z = mc.player.getTilePos()
d = z + 18

# Сцена и красная упаковка. Подарок — плоская ширма с объёмным бантом.
mc.setBlocks(x-18, y-1, z+13, x+18, y-1, z+27, 35, 0)
mc.setBlocks(x-11, y, d, x+11, y+13, d, 35, 14)
mc.setBlocks(x-12, y+14, d, x+12, y+15, d, 35, 14)
mc.setBlocks(x-11, y+7, d, x+11, y+7, d, 41)
mc.setBlocks(x-1, y, d, x+1, y+15, d, 41)
for side in [-1, 1]:
    for j in [2, 3, 4, 5]:
        mc.setBlock(x+side*j, y+16, d, 41)
    mc.setBlocks(x+side*5, y+17, d, x+side*5, y+18, d, 41)
    for j in [2, 3, 4]:
        mc.setBlock(x+side*j, y+18, d, 41)
    mc.setBlock(x+side, y+17, d, 41)
mc.setBlocks(x-1, y+15, d-1, x+1, y+16, d, 89)

print("Открой Minecraft. Следи за лампами, потом за дорожкой!")
sleep(4)

# ЗАДАНИЕ 1. Четыре ряда, в каждом пять ламп.
lights = 0
for row in range(4):
    for lamp in range(5):
        mc.setBlock(x+8-4*lamp, y+1+4*row, d-1, 89)
        lights += 1
        sleep(0.13)
    sleep(0.35)

# ЗАДАНИЕ 2. Девять поперечных рядов, в каждом три алмазных блока.
tiles = 0
for step in range(9):
    for tile in range(3):
        mc.setBlock(x+1-tile, y-1, z+4+step, 57)
        tiles += 1
        sleep(0.06)
    sleep(0.12)

# Две части пароля. Считаем только команды в двух заданиях.
if lights != 4*5 or tiles != 9*3:
    print("Сейф пока закрыт. Проверь четыре числа в range и перезапусти программу.")
    raise SystemExit
mc.postToChat("CODE?  ->  Python")
print("Сначала число ламп из задания 1, потом число плит из задания 2.")
print("Запиши два ответа подряд, без пробела и без сложения.")
answer = input("Код сейфа: ")
while answer.strip() != str(lights) + str(tiles):
    answer = input("Подсказка: ряды умножь на места в ряду. Код: ")

print("Верно! Переключись в Minecraft. Посмотри чуть выше центра подарка.")
sleep(4)
for number in [3, 2, 1]:
    mc.postToChat(str(number))
    sleep(1)

# Ширма раскрывается от середины к краям. Удаляем только её два слоя.
mc.setBlocks(x, y, d-1, x, y+18, d, 0)
for k in range(1, 13):
    for side in [-1, 1]:
        a = x + side*k
        mc.setBlocks(a, y, d-1, a, y+18, d, 0)
    sleep(0.12)

# Ствол и четыре яруса. Каждый ярус состоит из трёх сужающихся слоёв.
t = z + 23
mc.setBlocks(x-1, y, t-1, x+1, y+13, t+1, 17)
for level in range(4):
    for layer in range(3):
        w = 8 - 2*level - layer
        h = y + 3 + 3*level + layer
        mc.setBlocks(x-w, h, t-2, x+w, h, t+2, 35, 13)
        sleep(0.11)
    # Две игрушки на каждой стороне ветки, кроме самой макушки.
    if level < 3:
        for side in [-1, 1]:
            mc.setBlock(x+side*(6-2*level), h-1, t-3, 35, 14)
            mc.setBlock(x+side*(5-2*level), h, t-3, 35, 3)

# Три маленьких подарка под ёлкой. Ленты золотые.
colors = [11, 14, 10]
for gift in range(3):
    a = x + 5 - 5*gift
    mc.setBlocks(a-1, y, t-4, a+1, y+1, t-2, 35, colors[gift])
    mc.setBlocks(a, y, t-4, a, y+1, t-2, 41)
    mc.setBlock(a, y+2, t-3, 41)
    sleep(0.18)

# Бегущие огни. На верхних ярусах лампы стоят ближе друг к другу.
for level in range(4):
    for lamp in range(5):
        a = x + (2-lamp)*(4-level)
        h = y + 3 + 3*level
        mc.setBlock(a, h, t-3, 89)
        sleep(0.09)

# Светящаяся звезда на верхушке.
mc.setBlocks(x-2, y+16, t, x+2, y+16, t, 89)
mc.setBlocks(x, y+14, t, x, y+18, t, 89)
for side in [-1, 1]:
    mc.setBlock(x+side, y+15, t, 41)
    mc.setBlock(x+side, y+17, t, 41)
sleep(0.6)

# Световые цифры. Читаем слева направо, глядя вдоль +Z.
digits = [
    ["111", "001", "111", "100", "111"],
    ["111", "101", "101", "101", "111"],
    ["111", "001", "111", "100", "111"],
    ["111", "001", "010", "010", "010"]
]
starts = [17, 13, -11, -15]
for n in range(4):
    for row in range(5):
        for col in range(3):
            if digits[n][row][col] == "1":
                mc.setBlock(x+starts[n]-col, y+9-row, t, 89)
    sleep(0.26)

# Две вспышки из цветной шерсти и светокамня. Взрывчатки нет.
for side in [-1, 1]:
    a = x + side*13
    mc.setBlock(a, y+15, t, 89)
    for r in [1, 2, 3]:
        for dx, dy in [(1,0), (-1,0), (0,1), (0,-1),
                       (1,1), (1,-1), (-1,1), (-1,-1)]:
            if r == 3:
                mc.setBlock(a+dx*r, y+15+dy*r, t, 89)
            else:
                mc.setBlock(a+dx*r, y+15+dy*r, t, 35, colors[r-1])
        sleep(0.16)

mc.postToChat("Happy New Year " + answer.strip() + "!")
print("С Новым годом! Ваш код стал частью праздника!")
