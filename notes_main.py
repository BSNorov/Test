name = input("Введите ваше имя: ").strip()

while not name:
    name = input("Имя не может быть пустым. Введите имя: ").strip()

print(f"Здравствуйте, {name}!")

risk = 0
max_attempts = 5

while True:
    antivirus = input("Включен ли антивирус? (да/нет): ").strip().lower()

    if antivirus == "да":
        antivirus_status = "Антивирус включен"
        break
    elif antivirus == "нет":
        antivirus_status = "Антивирус выключен"
        risk += 25
        break
    else:
        print("Ошибка! Введите да или нет")

print(antivirus_status)

while True:
    firewall = input("Включен ли межсетевой экран? (да/нет): ").strip().lower()

    if firewall == "да":
        firewall_status = "Межсетевой экран включен"
        break
    elif firewall == "нет":
        firewall_status = "Межсетевой экран выключен"
        risk += 25
        break
    else:
        print("Ошибка! Введите да или нет")

print(firewall_status)

while True:
    try:
        wrong_attempts = int(input("Введите количество неправильных попыток входа: "))

        if wrong_attempts < 0:
            print("Ошибка! Количество попыток не может быть отрицательным")
        else:
            break

    except ValueError:
        print("Ошибка! Введите целое число")

if wrong_attempts < max_attempts:
    wrong_attempts_status = "Количество неправильных попыток в норме"

elif wrong_attempts == max_attempts:
    wrong_attempts_status = "Достигнуто максимальное количество попыток"
    risk += 30

else:
    wrong_attempts_status = "Превышено максимальное количество попыток"
    risk += 30

print(wrong_attempts_status)

role = input("Введите роль пользователя: ").strip().lower()

if role == "администратор":
    role_status = "Администратор системы"
    role_access = "Полный доступ"

elif role == "оператор":
    role_status = "Оператор системы"
    role_access = "Стандартный доступ"

elif role == "гость":
    role_status = "Гость"
    role_access = "Ограниченный доступ"

else:
    role_status = "Неизвестная роль"
    role_access = "Доступ запрещен"

while True:
    second_factor = input("Подтвержден ли второй фактор? (да/нет): ").strip().lower()

    if second_factor == "да":
        second_factor_status = "Второй фактор подтвержден"
        break

    elif second_factor == "нет":
        second_factor_status = "Второй фактор не подтвержден"
        risk += 20
        break

    else:
        print("Ошибка! Введите да или нет")

print(second_factor_status)

if risk < 25:
    risk_status = "Низкий"

elif risk < 50:
    risk_status = "Средний"

elif risk < 75:
    risk_status = "Высокий"

else:
    risk_status = "Критический"

if role not in ("администратор", "оператор", "гость"):
    role_access = "Доступ запрещен"
    access_reason = "Неизвестная роль пользователя"

elif wrong_attempts >= max_attempts:
    role_access = "Доступ запрещен"
    access_reason = "Достигнут или превышен лимит попыток входа"

elif second_factor != "да":
    role_access = "Доступ запрещен"
    access_reason = "Второй фактор не подтвержден"

elif risk >= 75:
    role_access = "Доступ запрещен"
    access_reason = "Критический уровень риска"

else:
    access_reason = "Проверки доступа пройдены"

print("\n" + "=" * 50)
print("ИТОГОВЫЙ ОТЧЕТ СИСТЕМЫ БЕЗОПАСНОСТИ")
print("=" * 50)

print(f"Пользователь: {name}")
print(f"Антивирус: {antivirus_status}")
print(f"Межсетевой экран: {firewall_status}")
print(f"Неправильных попыток входа: {wrong_attempts}")
print(f"Статус попыток: {wrong_attempts_status}")
print(f"Баллы риска: {risk}/100")
print(f"Уровень риска: {risk_status}")
print(f"Роль пользователя: {role_status}")
print(f"Двухфакторная аутентификация: {second_factor_status}")
print(f"Доступ к системе: {role_access}")
print(f"Причина решения: {access_reason}")

print("=" * 50)
print("РЕКОМЕНДАЦИИ ПО БЕЗОПАСНОСТИ")
print("=" * 50)

if antivirus == "нет":
    print("- Включите антивирус")

if firewall == "нет":
    print("- Включите межсетевой экран")

if wrong_attempts >= max_attempts:
    print("- Проверьте подозрительные попытки входа")

if second_factor == "нет":
    print("- Подтвердите второй фактор аутентификации")

if role not in ("администратор", "оператор", "гость"):
    print("- Проверьте роль пользователя")

if risk == 0 and role in ("администратор", "оператор", "гость"):
    print("Угрозы по заданным критериям не обнаружены")

print("=" * 50)
print("Проверка безопасности завершена")
