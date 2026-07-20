'''k = int(input('Введите число'))
s = 0
for _ in range(k):
    number = int(input('Введите число'))
    if number % 6 == 0:
        s += number
print(s)'''

#Ex 1

'''N = int(input('Введите число - '))
sum = 0
for i in range (0, N+1):
    if i % 2 == 0:
        sum += i
        print('числла которые считаем - ', i)
print('сумма = ', sum)'''

# Ex 2

'''T = int(input('Введите число до 35 включительно'))
for i in range (1, T+1):
    if i in (7, 13, 21, 29):
        continue
    print( 'числа - ', i)'''

# Ex 3

'''N = int(input('Введите число - '))
for i in range (1, N+1):
    if i % 2 == 0:
        print(i, ' в степени 2  = ', i ** 2)
    else:
        print(i, ' в степени 3 = ', i ** 3)
'''

# Ex 3

'''N = int(input("Введите число - "))
for i in range (1, N+1):
    if i % 2 == 0:
        print(i, 'число четное, в квадрате = ', i ** 2)
    else:
        print(i, 'число не четное, в кубе = ', i ** 3)'''













