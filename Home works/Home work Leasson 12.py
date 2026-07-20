# Ex 1

'''q = input('Введите строку ')
q = list(q)
q.remove('a')
q.remove('e')
q.remove('u')
print(q)
'''
import math
from operator import index

# или так

'''q = list(input('Введите строку'))
for i in 'aeu':
    while i in q:
        q.remove(i)
print(q)'''

#еще пример

'''q = list(input('Vvedite stroku'))
q.remove('a')
q.remove('e')
q.remove('u')
print(q)'''


# Ex 2

'''numbers = []
for i in range(10): # tyt ne ponyatno s range
    newNumbers = int(input('Vvedite chislo :'))
    numbers.append(newNumbers)
print(numbers)

for q in numbers[:]: # i ne ponyatno pochemu nuzno novuy spisok sozdavat
    if q < 5:
        numbers.remove(q)
print(numbers)

if numbers:
    print(sum(numbers) // len(numbers))
else:print('spisok pust')
'''

'''numbers = []
for i in range(10):
    newNumber = int(input('Vvedite chislo - '))
    numbers.append(newNumber)

for i in numbers:
    if i < 5:
        numbers.remove(i)
if numbers:
    print(sum(numbers)//len(numbers))
else:print('spisok pust')'''


#Ex 3
'''
numbers = []
for i in range(10):
    neNumbers = int(input('Vvedite chislo (otricatelnoe ili polozhutelnoe - '))
    numbers.append(neNumbers)
numbers.sort(reverse=True)
print(numbers)
for r in range(len(numbers)):
    if r % 2 == 0 and numbers[r] % 3 == 0:
        print(math.prod(numbers))

'''
'''
numbers = []
for i in range (10):
    newNumber = (input('Введите целое число '))
    numbers.append(newNumber)
numbers.sort(reverse=True)
print(numbers)
if numbers.index() // 2 ==0:
    numbers 
'''





'''numbers = []
for i in range(10):
    newNumbers = int(input('Vvedite chislo - '))
    numbers.append(newNumbers)
numbers.sort(key=abs,reverse=True)
print(numbers)
numbersTwo = []
for q in range(len(numbers)):
    if q % 2 == 0 and numbers[q] % 3 == 0:
        numbersTwo.append(numbers[q])
if numbersTwo:
    print(" result - ", math.prod(numbersTwo))
else:
    print("chisla ne podhodiat")'''


numbers = []
for q in range(10):
    newNumber = int(input('Введите число'))
    numbers.append(newNumber)
    numbers.sort(key=abs, reverse=True)
print(numbers)
secondNumber = []
for i in range(len(numbers)):
    if i % 2 == 0 and numbers[i] % 3 ==0:
        secondNumber.append(numbers[i])
if secondNumber:
    print('число ', math.prod(secondNumber))
else: print('Нет подходящего числа')



















