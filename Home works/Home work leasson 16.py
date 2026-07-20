#Ex1
'''dict = {
    'car' : 'автомобиль',
    'house' : 'дом',
    'raine' : 'дождь',
    'cloud' : 'облако',
    'book' : 'книга',
    'table' : 'стол',
    'gras' : 'трава',
    'fire' : 'огонь',
    'refuge' : 'беженец',
    'surface' : 'поверхность',
}
dictNew = dict.copy()
for i in range(5):
    rusWord = input('Введите русское слово ')
    engWord = input('Введите английское слово ( перевод) ')
    #dictNew.setdefault(rusWord, engWord) немного исправил синтаксис
    dictNew[rusWord] = engWord
for i, k in dictNew.items():
    print(i, ' | ', k)'''



#Ex2

dict = {
    'car' : 'автомобиль',
    'house' : 'дом',
    'raine' : 'дождь',
    'cloud' : 'облако',
    'book' : 'книга',
    'table' : 'стол',
    'gras' : 'трава',
    'fire' : 'огонь',
    'refuge' : 'беженец',
    'surface' : 'поверхность',
}
for i in dict:
    if len(i) < 6:
        print('Длина меньше 6 символов - ',i)
for w in dict:
    if len(w) > 5:
        print('Длина больше 5 символов - ', dict[w])



