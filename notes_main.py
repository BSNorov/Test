from mcpi.minecraft import Minecraft
from time import sleep

mc = Minecraft.create()
x, y, z = mc.player.getTilePos()
my_items = [42, 41, 57, 49, 89]
d = z + 14

# Голова и два уха.
mc.setBlocks(x-7, y, d, x+7, y+9, d, my_items[0])
mc.setBlocks(x-9, y+3, d, x-8, y+6, d, my_items[1])
mc.setBlocks(x+8, y+3, d, x+9, y+6, d, my_items[1])

# Два глаза берут материал из одной ячейки.
mc.setBlocks(x-5, y+5, d, x-3, y+7, d, my_items[2])
mc.setBlocks(x+3, y+5, d, x+5, y+7, d, my_items[2])

# Рот, стойка антенны и лампа.
mc.setBlocks(x-2, y, d, x+2, y+2, d, my_items[3])
mc.setBlocks(x, y+10, d, x, y+11, d, my_items[1])
mc.setBlock(x, y+12, d, my_items[4])

# Продлеваем дорожку за ворота. Индекс для ответа ищем в списке.
mc.setBlocks(x-1, y-1, z+2, x+1, y-1, z+31, my_items[2])
print("Рюкзак:", my_items)
answer = input("Какой индекс у обсидиана (ID 49)? ")
while answer.strip() != str(my_items.index(49)):
    answer = input("Считай с нуля. Введи индекс, а не ID материала: ")

# Даём время переключиться в Minecraft. Глаза мигнут дважды.
sleep(3)
for light in [89, 57, 89, 57]:
    my_items[2] = light
    mc.setBlocks(x-5, y+5, d, x-3, y+7, d, my_items[2])
    mc.setBlocks(x+3, y+5, d, x+5, y+7, d, my_items[2])
    sleep(0.45)

# Меняем обсидиан на воздух. Убираем по одному ряду снизу вверх.
my_items[3] = 0
for h in [0, 1, 2]:
    mc.setBlocks(x-2, y+h, d, x+2, y+h, d, my_items[3])
    sleep(0.4)

# Каждая арка состоит из двух стоек, перекладины и лампы.
# 35 — шерсть. Последнее число задаёт её цвет в классической MCPI.
colors = [14, 1, 4, 5, 3, 11, 10]
a = d + 3
for color in colors:
    mc.setBlocks(x-3, y, a, x-3, y+4, a, 35, color)
    mc.setBlocks(x+3, y, a, x+3, y+4, a, 35, color)
    mc.setBlocks(x-3, y+5, a, x+3, y+5, a, 35, color)
    mc.setBlock(x, y+5, a, my_items[4])
    a = a + 2
    sleep(0.55)
