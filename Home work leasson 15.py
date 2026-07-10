'''#Ex 1
import random

dictionart = {
"кот" : "cat",
"мышь" : "mouse",
"собака" : "dog",
"животные": "animals",
'автомобиль': 'car',
'солнце': 'sun',
'школа': 'school',
'яблоко': 'apple',
'дверь' : 'door',
'кровать' : 'bed',
'жаба': 'frog',
'дом': 'house'
}
word = input("Введите слово - ")
if word in dictionart:
    print('Слово ', word, ' переводиться как: ', dictionart[word])
else: print("Такого слова нет. Введите другое")'''
import random

#Ex 2

'''dictionary = {}
tickets = random.sample(range(1001),10)
for i in tickets:
    name = input('Введите имя и фамилию')
    dictionary[i] = name
for i in dictionary:
    print('# Билета ', i, '| Ф.И.О ', dictionary[i])


'''
'''
slovarb = {}
ticket = random.sample(range(1001), 10)
for i in ticket:
    name = input('Введите ФИО ')
    slovarb[i] = name
for i in slovarb:
    print('Номер билета - ', i, '|', ' ФИО - ', slovarb[i] )
'''

'''dic = {}
num = random.sample(range(1000),10)

for i in num:
    name = input('Введите ФИО')
    dic[i] = name
for i in dic:
    print('Номер билета - ', i, ' | ', ' ФИО ', dic[i])'''








