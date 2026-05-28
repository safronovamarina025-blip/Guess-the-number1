
# Версия с ограничением на 10 попыток
import random

secret = random.randint(1, 100)
max_attempts = 10

print(f"Угадай число от 1 до 100. У тебя {max_attempts} попыток.")

for attempt in range(1, max_attempts + 1):
    try:
        guess = int(input(f"Попытка {attempt}: "))
        
        if guess < secret:
            print("Больше")
        elif guess > secret:
            print("Меньше")
        else:
            print(f"Ты угадал с {attempt}-й попытки! Это число {secret}.")
            break
    except ValueError:
        print("Введи целое число!")

if guess != secret:
    print(f"Попытки кончились. Было загадано число {secret}.")
#A
