from mcpi.minecraft import Minecraft
import time

mc = Minecraft.create()

# Регистрация супергероя
print("=== РЕГИСТРАЦИЯ СУПЕРГЕРОЯ ===")

name = input("Как тебя зовут? ")
hero = input("Какой у тебя супергеройский псевдоним? ")
base = input("Как назовём твою секретную базу? ")
mission = input("Какая у тебя секретная миссия? ")

# Вывод информации в консоль
print("Герой: " + name)
print("Позывной: " + hero)
print("База: " + base)
print("Миссия: " + mission)

# Сообщения в Minecraft
mc.postToChat("Секретная система активирована!")
mc.postToChat("Личность героя: " + hero)

time.sleep(2)

mc.postToChat("Начинаем строительство базы " + base)

x, y, z = mc.player.getTilePos()
x = x + 10

# Обсидиановый фундамент
mc.setBlocks(x, y-1, z, x+14, y-1, z+14, 49)

# Алмазный корпус
mc.setBlocks(x, y, z, x+14, y+7, z+14, 57)

# Освобождаем внутреннее пространство
mc.setBlocks(x+1, y, z+1, x+13, y+6, z+13, 0)

time.sleep(2)

mc.postToChat("Устанавливаем панорамные окна!")

# Стеклянные стены
mc.setBlocks(x+1, y+2, z, x+13, y+5, z, 20)
mc.setBlocks(x+1, y+2, z+14, x+13, y+5, z+14, 20)
mc.setBlocks(x, y+2, z+1, x, y+5, z+13, 20)
mc.setBlocks(x+14, y+2, z+1, x+14, y+5, z+13, 20)

# Стеклянная крыша
mc.setBlocks(x+2, y+7, z+2, x+12, y+7, z+12, 20)

# Главный вход
mc.setBlocks(x+6, y, z, x+8, y+3, z, 0)

time.sleep(2)

mc.postToChat("Подключаем энергетическое ядро!")

# Золотая платформа
mc.setBlocks(x+5, y, z+5, x+9, y, z+9, 41)

# Светящееся энергетическое ядро
mc.setBlocks(x+6, y+1, z+6, x+8, y+3, z+8, 89)

# Стеклянная оболочка ядра
mc.setBlocks(x+5, y+1, z+5, x+5, y+4, z+9, 20)
mc.setBlocks(x+9, y+1, z+5, x+9, y+4, z+9, 20)
mc.setBlocks(x+6, y+1, z+5, x+8, y+4, z+5, 20)
mc.setBlocks(x+6, y+1, z+9, x+8, y+4, z+9, 20)
mc.setBlocks(x+5, y+4, z+5, x+9, y+4, z+9, 20)

# Освещение базы
mc.setBlock(x+2, y+6, z+2, 89)
mc.setBlock(x+12, y+6, z+2, 89)
mc.setBlock(x+2, y+6, z+12, 89)
mc.setBlock(x+12, y+6, z+12, 89)

time.sleep(2)

mc.postToChat("=== СТРОИТЕЛЬСТВО ЗАВЕРШЕНО ===")
mc.postToChat("Владелец базы: " + name)
mc.postToChat("Позывной: " + hero)
mc.postToChat("Штаб: " + base)
mc.postToChat("Твоя миссия: " + mission)
mc.postToChat("Удачи, " + hero + "!")

# Перемещаем героя внутрь базы
mc.player.setTilePos(x+3, y, z+3)
