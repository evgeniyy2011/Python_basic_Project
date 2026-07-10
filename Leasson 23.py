from os import write
from pickle import *

# z = {
#     "car": 'Audi',
#     'car3': 2,
#     'truck': "Zil"
# }

# with open('rrrrr.txt', "rb") as p:
#     mmm=load(p)
#     for i in z:
#         print(i, z[i])
import shutil
import os
# print(os.path.exists('rrrrr.txt'))
# print(os.path.isfile('rrrrr.txt'))
# os.rename('rrrrr.txt', 'xxx.txt'))
# os.remove('xxx.txt')
# print(os.getcwd())
# os.rmdir('/Users/evgeniy/sss/')

# os.('/Users/evgeniy/vvv')


# with open('/Users/evgeniy/vvv/test.txt', 'wt') as q:
    # q.write('hi')

# os.rmdir('/Users/evgeniy/PycharmProjects/PythonProject/xxx')

# os.rmdir('/Users/evgeniy/vvv/')

# shutil.rmtree('/Users/evgeniy/vvv/')

# print(os.listdir('.venv'))

# os.mkdir('')

# with open('lalalala.txt', 'w') as y:
#     y.write('lllllll')

# os.replace('ooo/test.txt', '.venv/lalalala.txt')

# 'print(os.listdir('.'))'

# os.rmdir('/Users/evgeniy/PycharmProjects/PythonProject/jjj')
#
# 'os.mkdir('jjj/lll')'
# 'print(os.listdir('.'))'

s = input()
q=s.replace("_", ' ')
print(q.title().replace(" ",""))