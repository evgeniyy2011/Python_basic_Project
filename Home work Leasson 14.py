
#Ex 1

'''q = set(input('Vvedite tekst'))
print(len(q))
'''
import random
from os.path import split

#Ex 2

'''first = set(random.sample(range(101), 20))
second = set(random.sample(range(101), 20))
print('Original -', first)
print('Original 2 - ', second)
print(first | second)
print(first & second)
print(first - second)'''

'''
firstSet = set(random.sample(range(100),20))
secondSet = set(random.sample(range(100),20))
print(firstSet|secondSet)
print(firstSet - secondSet)
print(firstSet & secondSet)

'''

'''firstNumbers = set(random.sample(range(101), 20))
secondNumbers = set(random.sample(range(101), 20))
print(firstNumbers)
print(secondNumbers)
print(firstNumbers - secondNumbers)
print(firstNumbers | secondNumbers)
print(firstNumbers & secondNumbers)'''


#Ex 3

word = input('Vvedite slova').split()
for i in word:
    print(i, ' -> ', len(set(i)))

