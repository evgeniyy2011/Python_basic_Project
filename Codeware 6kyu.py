# If we list all the natural numbers below 10 that are multiples of 3 or 5, we get 3, 5, 6 and 9. The sum of these multiples is 23.
# Finish the solution so that it returns the sum of all the multiples of 3 or 5 below the number passed in.
# Additionally, if the number is negative, return 0.
# Note: If a number is a multiple of both 3 and 5, only count it once.
# Courtesy of projecteuler.net (Problem 1)

import operator



# def solution(number):
#     counter = 0
#     if number < 0 :
#         return 0
#     for i in range(number):
#         if i % 3 ==0 or i %5 == 0:
#             counter+=i
#     return counter
#
# print(solution(10))






# Write a function that takes in a string of one or more words, and returns the same string, but with all words that have five or more letters reversed (just like the name of this kata). Strings passed in will consist of only letters and spaces. Spaces will be included only when more than one word is present.

# def spin_words(sentence):
#     new_list = []
#     for i in sentence.split(" "):
#         if len(i) >= 5:
#             new_list.append(i[::-1])
#         else: new_list.append(i)
#     return (" ".join(new_list))
#
# print(spin_words("words word of more"))


# You probably know the "like" system from Facebook and other pages. People can "like" blog posts, pictures or other items. We want to create the text that should be displayed next to such an item.
# Implement the function which takes an array containing the names of people that like an item. It must return the display text as shown in the examples:

# def likes(names):
#     new_list = ""
#     if len(names)==1:
#         new_list+=f"{names[0]} likes this"
#     elif len(names)==2:
#         new_list+= f"{names[0]} and {names[1]} like this"
#     elif len(names)==3:
#         new_list += f"{names[0]}, {names[1]} and {names[2]} like this"
#     elif len(names)>=4:
#         new_list += f"{names[0]}, {names[1]} and {len(names) - 2} others like this"
#     else: new_list += "no one likes this"
#     return new_list
#
#
# print(likes(["Alex", "Jacob", "Mark", "Max"]))

# import math
#
# def calculate_circle_area(radius):
#     return (radius**2)*math.pi


# def find_gcd(a, b):
#     q = set(i for i in range(1,a+1) if a%i==0)
#     v = set(c for c in range(1,b+1) if b%c==0)
#
#     return max(q.intersection(v))
#
# print(find_gcd(12,18))


def sum_of_digits(number):
    q = 0
    for i in str(abs(number)):
        q+=int(i)
    return q



print(sum_of_digits(-235))


