def first_fync (q):
    a = 1
    print('Привет из первой функции')

    def second_fync():
        global b
        b = 1
        for i in range(1,q):
            b *= i
        print('Привет из второй функции',a, 'число ', b)
    second_fync()
    print('переменная global - ', b)
first_fync(int(input('Введите число - ')))
