from mcpi.minecraft import Minecraft

mc = Minecraft.create()

# Ввод данных
name = input("Как назовём наше королевство? ")

# Обработка данных
x, y, z = mc.player.getTilePos()
x = x + 10

# Основание крепости
mc.setBlocks(x, y-1, z, x+16, y-1, z+16, 98)

# Стены крепости
mc.setBlocks(x, y, z, x+16, y+5, z+16, 98)

# Освобождаем внутренний двор
mc.setBlocks(x+1, y, z+1, x+15, y+5, z+15, 0)

# Четыре башни
mc.setBlocks(x, y, z, x+2, y+9, z+2, 98)
mc.setBlocks(x+14, y, z, x+16, y+9, z+2, 98)
mc.setBlocks(x, y, z+14, x+2, y+9, z+16, 98)
mc.setBlocks(x+14, y, z+14, x+16, y+9, z+16, 98)

# Золотые вершины башен
mc.setBlocks(x, y+10, z, x+2, y+10, z+2, 41)
mc.setBlocks(x+14, y+10, z, x+16, y+10, z+2, 41)
mc.setBlocks(x, y+10, z+14, x+2, y+10, z+16, 41)
mc.setBlocks(x+14, y+10, z+14, x+16, y+10, z+16, 41)

# Главный вход
mc.setBlocks(x+7, y, z, x+9, y+3, z, 0)

# Вывод результат
mc.postToChat("Королевство " + name + " построено!")
