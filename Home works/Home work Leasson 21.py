'''sp = [[3, 67], [78,45], [6,54], [57,34], [23,41]]
print(sorted(sp, key = lambda x: x[-1]))'''

'''q = str(input('Введите строку - '))
w = list(filter(lambda x: x.isdigit(), q))
print(w)'''

'''#Ex 1
stroka = str(input('Введите строку'))
q = list(filter(lambda x: x.isdigit(), stroka))
print(q)'''

#Ex 2
'''spisok =  list(input('Введите 10 элементов (только цифры) - '))

lambda x:(map(int, spisok))'''


'''s = list(input("Введите числа через пробел: "))
spisok = list(map(int, s))
print(spisok)
new_spisok = list(map(lambda x: x*2 if x%2==0 else x*3, spisok))

print(new_spisok)'''

#Используя лямбда-выражение и функцию filter создать программу, которая из введенной пользователем
#строки создает список, содержащий только цифровые символы.

'''stroka = str(input('Введите строку - '))
spisok = list(filter(lambda x: x.isdigit(), stroka))
print(spisok)'''

#Имеется список на 10 элементов, заполненный введенными пользователем числами.
#Необходимо на основе созданного списка создать новый список, в котором четные
#элементы первого списка умножены на 2, а нечетные на 3.
#Использовать функцию map() и лямбда-выражение.
#Вывести первоначальный список и получившийся список.
#Пример:
#первый список: [1, 2, 3, 4]
#получившийся список: [3, 4, 9, 8]

'''spisok = list(map(int(input('Введите список из 10 элементов - '))))
new_spisok = list(map(int(lambda x: x*2 if x%2==0 else x*3, spisok)))
print('Первый список: ', spisok)
print('получившийся список: ', new_spisok)
'''

'''spisok = str(input('Введите строку - '))
q = list(filter(lambda x: x.isalpha(), spisok))
print(q)
'''

'''spisok = list(map(int, input('Введите 10 цифр - ')))
new_spisok = list(map(lambda x: x*2 if x%2==0 else x*3, spisok))
print('Первоначальний список - ', spisok)
print('Новый список - ', new_spisok)
'''

s1 = {1,2,3,4,5,6}
s2 = {6,7,8,9}
print(s1&s2)









