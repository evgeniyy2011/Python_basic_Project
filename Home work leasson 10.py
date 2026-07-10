'''s = input('Введите строку')
result = ''
for i in range(len(s)):
    if i % 2 != 0:
        result += s[i]
print(result)'''

#Ex1

'''q = input('Введите буквы и символ')
symboly = q.count('y')
symbolY = q.count('Y')
symbols = q.count('s')
symbolS = q.count('S')
allSymboly = symboly + symbolY
allSymbols = symbols + symbolS
if 'y' in q or 'Y' in q:
    print('буква "y" встречается ', allSymboly, ' раз(a)')
if 's' in q or 'S' in q:
    print('буква "s" встречается ', allSymbols, ' раз(а)')
if allSymboly == 0 and allSymbols == 0:
    print('В введенном предложении нет букв "y" или "s" .')
'''

'''q = input('Введите символы')
symboly = q.count('y') + q.count('Y')
symbols = q.count('s') + q.count('S')
if symboly > 0:
    print('буква "y" встречается ', symboly, ' раз(a)')
if symbols > 0:
    print('буква "s" встречается ', symbols, ' раз(а)')
if symbols == 0 and symboly == 0:
    print('В введенном предложении нет букв "y" или "s" .')'''

#Ex 2

'''q = input('Введите текст')
# Можно и так записать
#newLine = q.lower()
#newLine2 = newLine.replace(' ', '')
newLine2 = q.lower(). replace(' ', '')
print(newLine2)'''



