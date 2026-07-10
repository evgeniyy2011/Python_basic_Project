'''fl = open('My File.txt')
print(* fl)
fl.close()
print(fl.closed)'''
from os import write

'''with open('My File.txt', 'wt') as fl:
    print(fl.closed)'''

'''s = [i for i in range(10)]
with open('My File.txt', 'wt') as fl:
    for i in s:
        print(i, file=fl)'''

# q= [i for i in range(10)]
# with open('rrrrr.txt', 'w') as o:
#     for i in range(10):
#         print(i, file=o)
#
# with open('rrrrr.txt') as o:
#     print(o.read())

# with open('rrrrr.txt') as o:
#     line= o.readline()
#     while line != "":
#         print(line)
#         line = o.readline()

# with open('rrrrr.txt') as o:
#         print(o.readlines())

# with open('rrrrr.txt') as o:
#     for i in o:
#         print(o.readline())

