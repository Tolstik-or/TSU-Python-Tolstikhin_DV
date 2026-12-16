import random


number = random.randint(1,100)
# print(number)
print('Давайте сыграем в игру: Я загадал число от 0 до 100. Угадайте его.')
failure = 0
counter = 1
        
def charac_checker(word):
    chalist = []
    chisla = '0123456789'
    for char in word:
        if char not in chisla: 
            chalist.append(False)
        else:
            chalist.append(True)
    if all(chalist) == True:
        return(True)
    else:
        return(False)


while (failure == 0):
    userinput = input('Введите ваше число: ')
    if userinput == '':
        print('Пустой ввод.')
    elif (charac_checker(userinput) == False):
            print('Это не число')
    else:
        userinput = int(userinput)
        if userinput == number:
            print('Вы победили!')
            print('Вы использовали попыток:', counter)
            failure = 1
        elif userinput > number:
            print('Ваше число больше загаданного.')
            counter += 1
        else:
            print('Ваше число меньше загаданного.')
            counter += 1