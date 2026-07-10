'''x = r = 1
while x < 10:
    while r < 10:
        print(x, '*',  r,  '=', x * r, end='|' )
        r += 1
    print()
    r = 1
    x += 1
'''
"""x = 0
while x <=10:
    print("Привет Мир!!!")
    x += 1"""

'''number = int(input("Введите Ваше число - "))
s = 0
while number:
    s += number % 10
    number //= 10
print(s)'''

'''number =  int(input("Введите Ваше число"))
suma = 0
while number:
    suma = suma + number % 10
    number //= 10
print(suma)'''

'''number = int(input('Введите Ваше число'))
suma=0
while number:
    suma=suma+number%10
    number = number // 10
print(suma)

'''

#Ex 1

'''N = int(input('Введите число'))
Zero = 0
while Zero<=N:
    print(Zero)
    Zero +=1'''

#Ex 2



'''Number = int (input('Vvedite chislo'))
suma_chetnux = 0
kol_chetnux = 0
while Number > 0:
    digit = Number % 10
    if digit % 2 ==0:
        kol_chetnux += 1
        suma_chetnux += digit
    Number //= 10
print(suma_chetnux)
print(kol_chetnux)'''

'''
Number = int(input('Vvedite Vashe Chislo'))
kol_chetnux = 0
sum_chetnux = 0
while Number > 0:
    digit = Number % 10
    if digit % 2 == 0:
        kol_chetnux += 1
        sum_chetnux += digit
    Number = Number // 10
print('Количество четных чисел - ', kol_chetnux)
print('Сумма четных чисел - ', sum_chetnux)
'''

# Ex3
'''print('Введите 2 положительных числа X, R. Х - должен быть меньше R')
X = int(input('Введите Х - '))
R = int(input('Введите R - '))
counter = 0
print("Вход", X, R, sep="\n")
print('Вывод:')
while X <= R:
    if X <=R :
        print(X)
    X +=1
    counter +=1
print("В промежутке от X до R -", counter, " чисел" )

'''

'''print('Введите два числа X и R. X должен быть меньшим чем R')
X = int(input('Введите число X - '))
R = int(input('Введите число R - '))
print('Вход:', X, R, sep='\n')
count = 0
print('Вывод:')
while X <= R:
    count +=1
    print(X)
    X += 1
print('В промежутке от X до R ', count, 'чисел(ла)')
'''












