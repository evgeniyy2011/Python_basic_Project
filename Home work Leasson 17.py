#Ex 1

'''def func1(R):
    return R**2
pi = 3.14
#int(input('Введите R радиус - '))
S = pi * func1(int(input('Введите R радиус - ')))
print('S = ', S)'''

'''# Второй вариант

def func2(R):
    pi = 3.14
    return pi * (R**2)
R = int(input('Введите радиус R - '))
print('S = ', func2(R))
'''
#Ex 2

'''def func3(q):
    counter_num = 0
    counter_num1 = 0
    for i in q:
        d = int(i)
        if d % 2 == 0 and d != 0 :
            counter_num +=1
            counter_num1 += d
    print(counter_num1)
    print(counter_num)
q = str(input('Введите целое число'))
func3(q)'''
'''
def func4 (x):
    counter_number = 0
    counter_chetnuh = 0
    for i in w:
        q = int(i)
        if q % 2 == 0 and q != 0:
            counter_number += q
            counter_chetnuh += 1
    print(counter_chetnuh)
    print(counter_number)
w = str(input('Введите целое число число - '))
func4(w)
'''

#Ex3

'''def func (q):
    fact = 1
    for i in range(1,e+1):
       fact = fact * i
    print('Факториал числа - ', e, ' = ', fact)
e = int(input('Введите число - '))
func(e)'''

'''def func (z):
    counter = 1
    for i in range(1,q+1):
        counter = counter * i
    print('факторила от числа -', q, ' = ', counter)

q = int(input('Введите целое число - '))
func(q)'''

import math
'''def new_func (a):
    return math.factorial(a)
z = int(input('Введите числло - '))
otvet = new_func(z)
print('Двойной факториал числа', z, 'равен', otvet)'''

import math

def one(q):
    return math.factorial(q)
a = int(input('Введите целое число - '))
two = one(a)
print('двойной факториал = ', two)





