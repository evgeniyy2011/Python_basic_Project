# Ex 1

'''numbers = tuple(i**2 for i in range (1, 16))
numbersTwo = sorted(numbers, reverse = True)
numbersTwo = tuple(numbersTwo)
print(numbersTwo)
'''

#Ex 2

'''letters = (['a', 'b'], ['c', 'd'], ['e', 'f'], ['g', 'h'])
for i in letters:
    i.insert(0,'!')
print(letters)
'''

'''letters = (['a', 'b'], ['c', 'd'], ['e', 'f'], ['g', 'h'])
for i in letters:
    i.insert(0,"!")
print(letters)'''










#Ex 3

'''first = tuple(int(input('Vvedite chislo')) for i in range(0,10))
firstTuple = tuple(sorted(first, reverse=True))
secondTuple = tuple(sorted(first))
print(first)
print(firstTuple)
print(secondTuple)
result = firstTuple + secondTuple
print(result)'''


numbers = tuple(int(input('Vvedite chislo')) for i in range(10))
print(tuple(sorted(numbers)))
print(tuple(sorted(numbers, reverse=True)))
print(tuple(sorted(numbers) + sorted(numbers, reverse=True) ))













