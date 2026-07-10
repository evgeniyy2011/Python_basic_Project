from operator import index
from time import clock_settime
from unicodedata import digit

#Ex 1

'''q = list(input('Ввести строку из цифр'))
result = [q[i] for i in range(len(q)) if i % 2 != 0]
print(result)
'''

#Ex 2

'''q = int(input('Введите натуральное число'))
result = [i**2 for i in range(1, q+1) if (i % 2 == 0) and (i % 5 == 0)]
print(result)'''

#Ex 3
'''
q = input("Введите номер билета состоящий из ХХХХХХ цифр")
result = [int (i) for i in q]
if sum(result[:3]) == sum(result[-3:]):
    print('win')
else:
    print('lose')

'''


#Ex 3

q = input('Введите номер Вашего билета состоящий из ХХХХХХ цифр')
w = [int (q[i]) for i in range(len(q))]
if sum(w[:3]) == sum(w[-3:]):
    print('win')
else:print('lose')













