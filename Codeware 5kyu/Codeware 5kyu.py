# Write an algorithm that takes an array and moves all of the zeros to the end, preserving the order of the other elements.
# move_zeros([1, 0, 1, 2, 0, 1, 3]) # returns [1, 1, 2, 1, 3, 0, 0]
from copy import deepcopy
from os import remove


# def move_zeros(lst):
#     new = []
#     new_zero = []
#     for i in lst:
#         if i != 0:
#             new.append(i)
#         if i == 0:
#             new_zero.append(i)
#     return new+new_zero
#
# print(move_zeros([1, 2, 0, 1, 0, 1, 0, 3, 0, 1]))
# move_zeros([1, 2, 0, 1, 0, 1, 0, 3, 0, 1])



# Move the first letter of each word to the end of it, then add "ay" to the end of the word. Leave punctuation marks untouched.


# def pig_it(text):
#     new_sentence = ""
#     for i in text.split():
#         # new_sentence += (i.replace(i[0]," ") + i[0])+ "ay"
#         if i.isalpha():
#             new_sentence += i[1:]+i[0]+"ay "
#         else:
#             new_sentence += i
#
#     return new_sentence.strip()
#
# print(pig_it('Pig latin is cool'))


# Write a function, which takes a non-negative integer (seconds) as input and returns the time in a human-readable format (HH:MM:SS)
#
# HH = hours, padded to 2 digits, range: 00 - 99
# MM = minutes, padded to 2 digits, range: 00 - 59
# SS = seconds, padded to 2 digits, range: 00 - 59
# The maximum time never exceeds 359999 (99:59:59)
#
# You can find some examples in the test fixtures.

# def make_readable(seconds):
#     hh = str(seconds// 3600)
#     mm = str((seconds % 3600) // 60)
#     ss = str(seconds%60)
#     return f"{hh.zfill(2)}:{mm.zfill(2)}:{ss.zfill(2)}"
#
# print(make_readable(359999))

# The rgb function is incomplete. Complete it so that passing in RGB decimal values will result in a hexadecimal representation being returned. Valid decimal values for RGB are 0 - 255. Any values that fall out of that range must be rounded to the closest valid value.
# Note: Your answer should always be 6 characters long, the shorthand with 3 will not work here.


# def dir_reduc(arr):
#     new = arr[:]
#
#     q = "EAST"
#     x = "WEST"
#     w = "NORTH"
#     c = "SOUTH"
#
#     v = 0
#
#     while v < len(new) - 1:
#         if (
#             new[v] == w and new[v + 1] == c
#             or new[v] == c and new[v + 1] == w
#             or new[v] == q and new[v + 1] == x
#             or new[v] == x and new[v + 1] == q
#         ):
#             del new[v:v + 2]
#
#             if v > 0:
#                 v -= 1
#         else:
#             v += 1
#
#     return new
#
#
# print(
#     dir_reduc(
#         ["NORTH", "SOUTH", "SOUTH", "EAST", "WEST", "NORTH", "WEST"]
#     )
# )

# def dir_reduc(arr):
#     new_arr = arr[:]
#     q = "NORTH"
#     w = "SOUTH"
#     e = "EAST"
#     r = "WEST"
#     v = 0
#     while v < len(new_arr)-1:
#         if (new_arr[v] == q and new_arr[v+1] == w or
#             new_arr[v] == w and new_arr[v+1] == q or
#             new_arr[v]== e and new_arr[v+1] == r or
#             new_arr[v] == r and new_arr[v+1]== e):
#             del new_arr[v:v+2]
#             if v>0:
#                 v-=1
#         else: v+=1
#     return new_arr
#
# print(dir_reduc(['NORTH', 'NORTH', 'EAST', 'SOUTH', 'EAST', 'EAST', 'SOUTH', 'SOUTH', 'SOUTH', 'NORTH']))
#



This time we want to write calculations using functions and get the results.





