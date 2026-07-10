# Ex1
'''Number1 = int(input('введите первое  число'))
Number2 = int(input('Введите второе число'))
Number3 = int(input('Введите третее число'))
# ищем минимальоне число
if Number1 <= Number2 and Number1 <= Number3:
    minNumber=Number1
elif Number2 <= Number1 and Number2 <= Number3:
    minNumber=Number2
else:
    minNumber=Number2

#Ищем максимальное число
if Number1>=Number2 and Number1>=Number3:
    maxNumber=Number1
elif Number2>=Number1 and Number2>=Number3:
    maxNumber=Number2
else:
    maxNumber=Number3
# Выводим результат
print('Сумма наибольшего и наименьшего числа = ', minNumber+maxNumber)'''
from asyncio.unix_events import can_use_pidfd

# Ex2

'''year=int(input('Введите год - '))
if year % 4 == 0:
    print('Год высокосный')
else:
    print('Год не высокосный')'''

# Ex3

"""month = int(input('Введите месяц Вашего рождения в формате от 1 - 12 - '))

month1 = 'Вы родились зимой'
month2 ='Вы родились зимой'
month3 ='Вы родились весной'
month4 ='Вы родились весной'
month5 ='Вы родились весной'
month6 ='Вы родились летом'
month7 ='Вы родились летом'
month8 ='Вы родились летом'
month9 ='Вы родились осенью'
month10 ='Вы родились осенью'
month11 ='Вы родились осенью'
month12 ='Вы родились зимой'

#match month1, month2, month3,month4,month5,month6,month7,month8,month9,month10,month11,month12:
match month:
    case 1:
        print(month1)
    case 2:
        print(month2)
    case 3:
        print(month3)
    case 4:
        print(month4)
    case 5:
        print(month5)
    case 6:
        print(month6)
    case 7:
        print(month7)
    case 8:
        print(month8)
    case 9:
        print(month9)
    case 10:
        print(month10)
    case 11:
        print(month11)
    case 12:
        print(month12)
"""

month = int(input('Введите месяц Вашего рождения в формате от 1 - 12 - '))
match month:
    case 12|1|2:
        print("Вы родились зимой")
    case 3|4|5:
        print('Вы родились весной')
    case 6|7|8:
        print("Вы родились летом")
    case 9|10|11:
        print('Вы родились осенью')
