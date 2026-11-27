import random

number = random.randint(1,100)
print('было загадано число от 1 до 100, его нужно угадать')
attempts = 0

while True:
    guess = int(input('угадай число от 1 до 100:'))
    attempts += 1
    if guess < number:
        print('больше')
    elif guess > number:
        print('меньше')
    else:
        print('угадал(а), число:',guess,'.попыток',attempts)
        break