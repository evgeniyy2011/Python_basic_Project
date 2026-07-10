'''def my_decoration (func):

    def wrapper():
        print('ДО')
        func()
        print('ПОСЛЕ')
    return wrapper

def my_func():
    print('ОСНОВНАЯ ФУНКЦИЯ!!!')

my = my_decoration(my_func)
my()'''
import time

'''def my_decoration (func):
    def wrapper(b):
        print('Do')
        func(b)
        print('Posle')
    return wrapper

@my_decoration
def my_func(a):
    return print(a ** a)

my_func(8)'''

'''
def my_decorator1(func):

    def wrapper():
        new = func().upper()+'!'
        return new
    return wrapper

def my_decorator2(func):

    def wrapper():
        new = func()+'?'
        return new
    return wrapper


@ my_decorator2
@ my_decorator1
def my_func():
    return ('Информатика')

print(my_func())
'''

#Ex 1
'''import time
def decorator (func):
    def wrapper (a):
        start_time = time.time()
        func(a)
        end_time = time.time()
        total_time = end_time - start_time
        print('Время = ', total_time)
        return func(a)
    return wrapper


@decorator
def facrorial(w):
    counter = 1
    for i in range(1, w+1):
        counter *= i
    return counter


chislo = int(input('Введите число - '))
peremennaya = facrorial(chislo)
print('Факториал Числа -', chislo, ' = ', peremennaya )
'''
import time
def dekorator (func):
    def timer(q):
        start_time = time.time()
        r = func(q)
        end_time = time.time()
        print('Начало замеров - ',start_time,'Конец замеров - ', end_time)
        return r
    return timer

@dekorator
def factorial(w):
    counter = 1
    for i in range(1, w+1):
        counter *= i
    return counter

num = int(input('Введите число'))
chislo = factorial(num)
print('факторила от числа ', num, ' = ', chislo)














