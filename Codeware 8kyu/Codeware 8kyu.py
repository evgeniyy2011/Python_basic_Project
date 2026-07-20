'''def even_or_odd(number):
    if number % 2 == 0:
        return "Even"
    else:
        return 'Odd'
print(even_or_odd())'''
from idlelib.replace import replace
from operator import truediv

# In this simple assignment you are given a number and have to make it negative. But maybe the number is already negative?
'''def make_negative( number ):
    if number > 0:
        return - number
    elif number < 0:
        return number
    else: return 0
print(make_negative(5))
print(make_negative(-10))
print(make_negative(0))'''


# You get an array of numbers, return the sum of all of the positives ones.

'''def positive_sum(arr):
    counter = 0
    for num in arr:
        if num > 0:
            counter += num
    return counter

positive_sum([1, -4, 7, 12])'''

#вариант 2
'''def positive_sum(arr):
    return sum(x for x in arr if x > 0 )
positive_sum(arr = [1, -4, 7, 12])'''

#Complete the solution so that it reverses the string passed into it.
'''
def solution(string):
    return string[::-1]

# Пример использования:
s = input("Введите строку: ")
print(solution(s))
'''

#We need a function that can transform a number (integer) into a string.

'''def number_to_string(num):
    return str(num)'''

#Complete the method that takes a boolean value and return a "Yes" string for true, or a "No" string for false.

'''def bool_to_word(boolean):
    return 'yes' if boolean else 'No'
'''

#Complete the square sum function so that it squares each number passed into it and then sums the results together.

'''def square_sum(numbers):
    return sum(x**2 for x in numbers)
'''

#Your goal is to write a function that removes the first and last characters of a string. You're given one parameter, the original string.
#Important: Your function should handle strings of any length ≥ 2 characters. For strings with exactly 2 characters, return an empty string.

'''def remove_char(s):
    for x in s:
        if len(s) > 2:
            x[1::-1]
        else: ""

    return x'''

'''def remove_char(s):
    return s[1:-1]'''

#Very simple, given a number, find its opposite (additive inverse).
'''def opposite(number):
   if number > 0:
       return - number
   elif number <= 0:
       return number'''

#Write a function that accepts a non-negative integer n and a string s as parameters, and returns a string of s repeated exactly n times.
'''def repeat_str(repeat, string):
    return repeat * string
print(repeat_str(10, 'Hello world'))'''

#Write a program that finds the summation of every number from 1 to num (both inclusive). The number will always be a positive integer greater than 0. Your function only needs to return the result, what is shown between parentheses in the example below is how you reach that result and it's not part of it, see the sample tests.
'''def summation(num):'''

#Write a program that finds the summation of every number from 1 to num (both inclusive). The number will always be a positive integer greater than 0. Your function only needs to return the result, what is shown between parentheses in the example below is how you reach that result and it's not part of it, see the sample tests.
'''def summation(num):
    counter = 0
    for i in range(num+1):
        counter += i
    return counter


print(summation(9))'''

'''def summation(num):
    return sum(range(num+1))'''



#Given an array of integers your solution should find the smallest integer.
'''def find_smallest_int(arr):
    return min(arr)'''

#Write a function that removes the spaces from the string, then return the resultant string.


'''def no_space(x):
    return x.replace(" ", "")'''


#Consider an array/list of sheep where some sheep may be missing from their place.
# We need a function that counts the number of sheep present in the array (true means present).

'''def count_sheeps(sheep):
    return sheep.count(True)'''


#

'''def string_to_number(s):
    return int(s)

print(string_to_number("1234"))'''

#Your task is to create a function that does four basic mathematical operations.
#The function should take three arguments - operation(string/char), value1(number), value2(number).
#The function should return result of numbers after applying the chosen operation.
#Examples(Operator, value1, value2) --> output

import math
'''
def basic_op(operator, value1, value2):
    if operator == '+':
        return value1+value2
    elif operator == '-':
        return value1-value2
    elif operator == '/':
        return value1/value2
    elif operator=='*':
        return value1 * value2

print(basic_op('*', 4, 7))'''


#Write a function to convert a name into initials. This kata strictly takes two words with one space in between them.
#The output should be two capital letters with a dot separating them.
#It should look like this:
#Sam Harris => S.H
#patrick feeney => P.F

'''def abbrev_name(name):
    q = name.split(' ')
    return f'{q[0][0].upper()}.{q[1][0].upper()}'''


#Nathan loves cycling.
#Because Nathan knows it is important to stay hydrated, he drinks 0.5 litres of water per hour of cycling.
#You get given the time in hours and you need to return the number of litres Nathan will drink, rounded down.

'''def litres(time):
    return int(time*0.5)
'''

'''def litres(time):
    return time // 2'''

'''print(litres(1))'''


#Introduction
#The first century spans from the year 1 up to and including the year 100, the second century - from the year 101 up to and including the year 200, etc.
#Task
#Given a year, return the century it is in.


'''def century(year):
    q =  year/100
    if year % 100 == 0:
        q = int(q)
    elif q != 0:
        q = int(q+1)
    return q'''

'''def century(year):
    return (year + 99) // 100'''

'''print(century(1901))'''

#Given a random non-negative number, you have to return the digits of this number within an array in reverse order.
'''def digitize(n):
    return (list(map(int, reversed(str(n)))))


print(digitize('12345'))
'''


#Timmy & Sarah think they are in love, but around where they live, they will only know once they pick a flower each. If one of the flowers has an even number of petals and the other has an odd number of petals it means they are in love.
#Write a function that will take the number of petals of each flower and return true if they are in love and false if they aren't.

'''def lovefunc( flower1, flower2 ):
    if flower1 % 2 ==0 and flower2 % 2 !=0:
        return True
    elif flower1 % 2 !=0 and flower2 % 2 ==0:
        return True
    else: return False

print(lovefunc(2,2))

#print(11/2)'''


#Create a function that accepts a parameter representing a name and returns the message: "Hello, <name> how are you doing today?".
#[Make sure you type the exact thing I wrote or the program may not execute properly]

'''def greet(name):
    return f"Hello, {name} how are you doing today?"

print(greet('Ryan'))'''


#Make a simple function called greet that returns the most-famous "hello world!".
#Style Points
#Sure, this is about as easy as it gets. But how clever can you be to create the most creative "hello world" you can think of? What is a "hello world" solution you would want to show your friends?

'''def greet():
    name = 'Hello world!'
    return name'''

#Can you find the needle in the haystack?
#Write a function findNeedle() that takes an array full of junk but containing one "needle"
#After your function finds the needle it should return a message (as a string) that says:
#"found the needle at position " plus the index it found the needle, so:

'''
def find_needle(haystack):
        return f'found the needle at position {haystack.index('needle')}'''

#Create a function which answers the question "Are you playing banjo?".
#If your name starts with the letter "R" or lower case "r", you are playing banjo!

'''def are_you_playing_banjo(name):
        if name[0].lower() == 'r':
                return name + ' plays banjo'
        else: return name + ' does not play banjo'

print(are_you_playing_banjo("Rikke"))'''

#Your classmates asked you to copy some paperwork for them. You know that there are 'n' classmates and the paperwork has 'm' pages.
#Your task is to calculate how many blank pages do you need. If n < 0 or m < 0 return 0.


'''def paperwork(n, m):
        if n>0 and m>0:
                return n*m
        else: return 0
        return
'''

#Given an array of integers, return a new array with each value doubled.
#For example:
#[1, 2, 3] --> [2, 4, 6]

'''def maps(a):
        new_list = list(map(lambda x: x*2, a))
        return new_list
print(maps([1, 2, 3]))
'''

#Write a function that takes an array of numbers and returns the sum of the numbers. The numbers can be negative or non-integer. If the array does not contain any numbers then you should return 0.

#Examples
#Input: [1, 5.2, 4, 0, -1]
#Output: 9.2

#Input: []
#Output: 0

#Input: [-2.398]
#Output: -2.398

'''def sum_array(a):
        return sum(a)
'''

#Implement a function which convert the given boolean value into its string representation.
#Note: Only valid inputs will be given.

'''def boolean_to_string(b):
        print(type(b))
        return str(b)
print(boolean_to_string(True))

'''


#Create a function that checks if a number n is divisible by two numbers x AND y. All inputs are positive, non-zero numbers.

'''def is_divisible(n,x,y):
        if n % x == 0 and n%y == 0:
                return True
        else: return False

print(is_divisible(8,3,4))'''


#There was a test in your class and you passed it. Congratulations!
#But you're an ambitious person. You want to know if you're better than the average student in your class.
#You receive an array with your peers' test scores. Now calculate the average and compare your score!
#Return true if you're better, else false!
'''
def better_than_average(class_points, your_points):
        suma_class_points = sum(class_points) // len(class_points)
        print(suma_class_points)
        if suma_class_points >= your_points:
                return False
        else: return True

print(better_than_average([12, 23, 34, 45, 56, 67, 78, 89, 90], 69))
'''


#Write a function which calculates the average of the numbers in a given array.
#Note: Empty arrays should return 0.

'''def find_average(numbers):
        if len(numbers) == 0:
                return 0
        else:
                return sum(numbers) // len(numbers)
'''

'''def find_average(numbers):
        return sum(numbers)/len(numbers) if numbers else 0'''

#Clock shows h hours, m minutes and s seconds after midnight.
#Your task is to write a function which returns the time since midnight in milliseconds.

'''def past(h, m, s):
        return h * 3600000 + m *60000 + s * 1000

print(past(0,1,4))'''

#This kata is about multiplying a given number by eight if it is an even number and by nine otherwise.
'''
def simple_multiplication(number) :
        if number % 2 == 0:
                return number*8
        else:
                return number*9
print(simple_multiplication(8))'''


#Given a set of numbers, return the additive inverse of each. Each positive becomes negatives, and the negatives become positives.
'''def invert(lst):
       new_list = list(map(lambda x: -x, lst))
       return new_list'''

'''def invert(lst):
        return [-x for x in lst]
'''

#Given an array of integers.
#Return an array, where the first element is the count of positives numbers and the second element is sum of negative numbers. 0 is neither positive nor negative.
#If the input is an empty array or is null, return an empty array.
#Example
#For input [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, -11, -12, -13, -14, -15], you should return [10, -65].

'''def count_positives_sum_negatives(arr):
    if not arr:
        return []
    counter_positiv = 0
    counter_negativ = 0
    for x in arr:
        if x > 0:
            counter_positiv += 1
        elif x < 0:
            counter_negativ += x
    return [counter_positiv, counter_negativ]


print(count_positives_sum_negatives([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, -11, -12, -13, -14, -15]))
'''


#Given an array of integers.
#Return an array, where the first element is the count of positives numbers and the second element is sum of negative numbers. 0 is neither positive nor negative.
#If the input is an empty array or is null, return an empty array.
#Example
#For input [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, -11, -12, -13, -14, -15], you should return [10, -65].

"""def count_positives_sum_negatives(arr):
    if not arr:
        return []
    counter_positive = 0
    counter_negative = 0
    for x in arr:
        if x > 0:
            counter_positive += 1
        elif x<0:
            counter_negative += x
    return [counter_positive, counter_negative]
print(count_positives_sum_negatives([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, -11, -12, -13, -14, -15]))
"""


#Sentence Smash
#Write a function that takes an array of words and smashes them together into a sentence and returns the sentence. You can ignore any need to sanitize words or add punctuation, but you should add spaces between each word. Be careful, there shouldn't be a space at the beginning or the end of the sentence!

"""def smash(words):
    return " ".join(words)
print(smash(["hello", "amazing", "world"]))"""


#Write a function which converts the input string to uppercase.
'''def make_upper_case(s):
    return s.upper()'''




#You will be given an array a and a value x. All you need to do is check whether the provided array contains the value.
#a can contain numbers or strings. x can be either.
#Return true if the array contains the value, false if not.

'''def check(seq, elem):
    for x in seq:
        if x == elem:
            return True
    return False
    for x in seq:
        if x == elem:
            return True
    return False'''
'или'
'''def check(seq, elem):
    return elem in seq'''

#Given a string of digits, you should replace any digit below 5 with '0' and any digit 5 and above with '1'. Return the resulting string.
#Note: input will never be an empty string
'''
def fake_bin(x):
    lst = []
    for i in x:
        if int(i)<5:
            lst.append("0")
        else:
            lst.append("1")
    return "".join(lst)

print(fake_bin("45385593107843568"))'''




#Given a non-empty array of integers, return the result of multiplying the values together in order. Example:

'''import math
def grow(arr):
    return math.prod(arr)
'''

#Write function bmi that calculates body mass index (bmi = weight / height2).
#if bmi <= 18.5 return "Underweight"
#if bmi <= 25.0 return "Normal"
#if bmi <= 30.0 return "Overweight"
#if bmi > 30 return "Obese"

'''def bmi(weight, height):
    bmi=weight/height**2
    if bmi <= 18.5:
        return "Underweight"
    elif bmi <= 25.0:
        return "Normal"
    elif bmi <= 30.0:
        return "Overweight"
    elif bmi > 30:
        return "Obese"
print((bmi(80, 1.80)))'''


#Create a function with two arguments that will return an array of the first n multiples of x.
#Assume both the given number and the number of times to count will be positive numbers greater than 0.
#Return the results as an array or list ( depending on language ).

'''def count_by(x, n):
    return list(range(x, (n+1)*x, x))
print(count_by(50, 5))'''


#Build a function that returns an array of integers from n to 1 where n>0.
#Example : n=5 --> [5,4,3,2,1]

'''def reverse_seq(n):
    lst = list(range(1, n+1))
    lst.reverse()
    return return list(range(n, 0, -1))
print(reverse_seq(5))'''


#Ribonucleic acid, RNA, is the primary messenger molecule in cells. RNA differs slightly from DNA its chemical structure and contains no Thymine. In RNA Thymine is replaced by another nucleic acid Uracil ('U').
#Create a function which translates a given DNA string into RNA.
#For example:
#"GCAT"  =>  "GCAU"
#The input string can be of arbitrary length - in particular, it may be empty. All input is guaranteed to be valid, i.e. each input string will only ever consist of 'G', 'C', 'A' and/or 'T'.


"""def dna_to_rna(dna):
    return dna.replace('T', "U")"""


#A hero is on his way to the castle to complete his mission. However, he's been told that the castle is surrounded with a couple of powerful dragons! each dragon takes 2 bullets to be defeated, our hero has no idea how many bullets he should carry.. Assuming he's gonna grab a specific given number of bullets and move forward to fight another specific given number of dragons, will he survive?
#Return true if yes, false otherwise :)

'''def hero(bullets, dragons):
    if bullets >= dragons * 2:
        return True
    else: return False


print(hero(1500, 751))
'''


#You were camping with your friends far away from home, but when it's time to go back, you realize that your fuel is running out and the nearest pump is 50 miles away! You know that on average, your car runs on about 25 miles per gallon. There are 2 gallons left.
#Considering these factors, write a function that tells you if it is possible to get to the pump or not.
#Function should return true if it is possible and false if not.


'''def zero_fuel(distance_to_pump, mpg, fuel_left):
    if fuel_left * mpg >= distance_to_pump:
        return True
    else: return False
print(zero_fuel(100, 50, 1))'''


#Description:
#Rules of the "Rock, Paper, Scissors" game are:
#Rock beats Scissors,
#Scissors beat Paper,
#Paper beats Rock,
#Two identical moves are a draw.
#Let's play! You will be given valid moves of two Rock, Paper, Scissors players, and have to return which player won: "Player 1 won!" for player 1, and "Player 2 won!" for player 2. In case of a draw return Draw!.
#Examples:
#"scissors",     "paper"     --> "Player 1 won!"
#"scissors",     "rock"      --> "Player 2 won!"
#"paper",        "paper"     --> "Draw!"



'''def rps(p1, p2):
    if p1 == p2:
        return "Draw!"
    if (p1== "scissors" and p2 == "paper") or (p1== "paper" and p2 == "rock") or (p1 == "rock" and p2 == "scissors" ):
        return "Player 1 won!"
    else: return "Player 2 won!"

print(rps('rock', 'scissors'))'''


'''def rps(p1, p2):
    beats = {
        "rock" :"scissors",
        "scissors": "paper",
        "paper":"rock"
    }
    if beats[p1] == p2:
        return "Player 1 won!"
    if beats[p2] == p1:
        return "Player 2 won!"
    else: return "Draw!"

print(rps('scissors','scissors' ))'''

#If you can't sleep, just count sheeps!!
#Task:
#Given a non-negative integer, 3 for example, return a string with a murmur: "1 sheep...2 sheep...3 sheep...". Input will always be valid, i.e. no negative integers.

'''def count_sheep(n):
    result = ''
    for i in range(1,1+n):
        result += str(i)+' sheep...'
    return result
print(count_sheep(7))
'''

#Write a function to split a string and convert it into an array of words.

'''def string_to_array(s):
    return s.split(" ")
print(string_to_array("Robin Singh"))'''


#Your task is to make two functions ( max and min, or maximum and minimum, etc., depending on the language ) that receive a list of integers as input, and return the largest and lowest number in that list, respectively. Each function returns one number.
#Examples (Input -> Output)
#* [4,6,2,1,9,63,-134,566]         -> max = 566, min = -134
#* [-52, 56, 30, 29, -54, 0, -110] -> min = -110, max = 56
#* [42, 54, 65, 87, 0]             -> min = 0, max = 87
#* [5]                             -> min = 5, max = 5
#Notes
#You may consider that there will not be any empty arrays/vectors.

'''def minimum(arr):
    return min(arr)

def maximum(arr):
    return max(arr)

print(minimum([-52, 56, 30, 29, -54, 0, -110]))
print(maximum([-52, 56, 30, 29, -54, 0, -110]))'''


#Complete the function so that it finds the average of the three scores passed to it and returns the letter value associated with that grade.

'''def get_grade(s1, s2, s3):
    avg = (s1 + s2 + s3) / 3
    if avg >= 90:
        return 'A'
    elif avg >= 80 and avg<90:
        return 'B'
    elif avg >= 70 and avg <80:
        return 'C'
    elif avg >= 60 and avg <70:
        return 'D'
    else: return 'F'
print(get_grade(70, 70, 100))'''


#Complete the solution so that it reverses all of the words within the string passed in.
#Words are separated by exactly one space and there are no leading or trailing spaces.

'''def reverse_words(s):
    new = s.split(' ')
    new2 = new[::-1]
    return ' '.join(new2)
print(reverse_words("hello world!"))'''


#Jenny has written a function that returns a greeting for a user. However, she's in love with Johnny, and would like to greet him slightly different. She added a special case to her function, but she made a mistake.

'''def greet(name):
    if name == "Johnny":
        return "Hello, my love!"
    else: return "Hello, {name}!".format(name=name)

print(greet('Johnn'))'''


#Our football team has finished the championship.
#Our team's match results are recorded in a collection of strings. Each match is represented by a string in the format "x:y", where x is our team's score and y is our opponents score.
#For example: ["3:1", "2:2", "0:1", ...]
#Points are awarded for each match as follows:
#if x > y: 3 points (win)
#if x < y: 0 points (loss)
#if x = y: 1 point (tie)
#We need to write a function that takes this collection and returns the number of points our team (x) got in the championship by the rules given above.
#Notes:
#our team always plays 10 matches in the championship
#0 <= x <= 4
#0 <= y <= 4

'''def points(games):
    counter = 0
    for i in games:
        x,y = i.split(':')
        x = int(x)
        y = int(y)
        if x> y:
            counter+=3
        elif x==y:
            counter +=1
    return counter
print(points(['1:0','2:0','3:0','4:0','2:1','3:1','4:1','3:2','4:2','4:3']))'''


'''def points(games):
    counter = 0
    for i in games:
        q,w= map(int, i.split(':'))
        if q>w:
            counter+=3
        elif q==w:
            counter+=1
    return counter
print(points(['1:0','2:0','3:0','4:0','2:1','3:1','4:1','3:2','4:2','4:3']))'''

#I'm new to coding and now I want to get the sum of two arrays... Actually the sum of all their elements. I'll appreciate for your help.
#P.S. Each array includes only integer numbers. Output is a number too.

'''import math
def array_plus_array(arr1,arr2):
    return sum(arr1) + sum(arr2)
print(array_plus_array([1, 2, 3], [4, 5, 6]))'''


#Task
#Sum all the numbers of a given array ( cq. list ), except the highest and the lowest element ( by value, not by index! ).
#The highest or lowest element respectively is a single element at each edge, even if there are more than one with the same value.
#Mind the input validation.
#Example
#{ 6, 2, 1, 8, 10 } => 16
#{ 1, 1, 11, 2, 3 } => 6
#Input validation
#If an empty value ( null, None, Nothing, nil etc. ) is given instead of an array, or the given array is an empty list or a list with only 1 element, return 0.

'''def sum_array(arr):
    if not arr or len(arr) < 3:
        return 0

    return sum(arr) - min(arr) - max(arr)
print(sum_array([6, 2, 1, 8, 10]))'''


#You are given the length and width of a 4-sided polygon. The polygon can either be a rectangle or a square.
#If it is a square, return its area. If it is a rectangle, return its perimeter.
#Example(Input1, Input2 --> Output):
#6, 10 --> 32
#3, 3 --> 9
#Note: for the purposes of this kata you will assume that it is a square if its length and width are equal, otherwise it is a rectangle.
'''
def area_or_perimeter(l , w):
    if l / w == 1:
        return l*w
    else: return 2 * (l+w)
print(area_or_perimeter(4, 4))'''


#Create a function that gives a personalized greeting. This function takes two parameters: name and owner.
#Use conditionals to return the proper message:
#case	return
#name equals owner	'Hello boss'
#otherwise	'Hello guest'

'''def greet(name, owner):
    if name == owner:
        return 'Hello boss'
    else: return 'Hello guest'

print(greet('Daniel', 'Daniel'))'''


#Write function RemoveExclamationMarks which removes all exclamation marks from a given string.

'''def remove_exclamation_marks(s):
    return s.replace('!','')
print(remove_exclamation_marks("Hi! Hello!"))'''

#Аfter a hard quarter in the office you decide to get some rest on a vacation. So you will book a flight for you and your girlfriend and try to leave all the mess behind you.
#You will need a rental car in order for you to get around in your vacation. The manager of the car rental makes you some good offers.
#Every day you rent the car costs $40. If you rent the car for 7 or more days, you get $50 off your total. Alternatively, if you rent the car for 3 or more days, you get $20 off your total.
#Write a code that gives out the total amount for different days(d).

'''def rental_car_cost(d):

    if d <3:
        return d *40
    elif d >=3 and d<7:
        return (d*40)-20
    else: return (d*40)-50
print(rental_car_cost(4))'''


#Given an array of integers as strings and numbers, return the sum of the array values as if all were numbers.
#Return your answer as a number.

'''def sum_mix(arr):
    counter = 0
    for q in arr:
        counter+=int(q)
    return counter
print(sum_mix([9, 3, '7', '3']))'''


#All of the animals are having a feast! Each animal is bringing one dish. There is just one rule: the dish must start and end with the same letters as the animal's name. For example, the great blue heron is bringing garlic naan and the chickadee is bringing chocolate cake.
#Write a function feast that takes the animal's name and dish as arguments and returns true or false to indicate whether the beast is allowed to bring the dish to the feast.
#Assume that beast and dish are always lowercase strings, and that each has at least two letters. beast and dish may contain hyphens and spaces, but these will not appear at the beginning or end of the string. They will not contain numerals.

'''
def feast(beast, dish):
    if beast[0] == dish[0] and beast[-1] == dish[-1]:
        return True
    else: return False

print(feast("brown bear", "bear clawr"))'''

#Given a month as an integer from 1 to 12, return to which quarter of the year it belongs as an integer number.
#For example: month 2 (February), is part of the first quarter; month 6 (June), is part of the second quarter; and month 11 (November), is part of the fourth quarter.
#Constraint:
#1 <= month <= 12
'''
def quarter_of(month):
    if month >=1 and month <=3:
        return 1
    elif month>=4 and month<=6:
        return 2
    elif month>=7 and month<=9:
        return 3
    else: return 4'''


#Given a string, you have to return a string in which each character (case-sensitive) is repeated once.
#Examples (Input -> Output):
#* "String"      -> "SSttrriinngg"
#* "Hello World" -> "HHeelllloo  WWoorrlldd"
#* "1234!_ "     -> "11223344!!__  "

'''def double_char(s):
    conter = []
    for i in s:
        conter.append(i*2)
    return ''.join(conter)
print(double_char("String"))'''



#It's the academic year's end, fateful moment of your school report. The averages must be calculated. All the students come to you and entreat you to calculate their average for them. Easy ! You just need to write a script.
#Return the average of the given array rounded down to its nearest integer.
#The array will never be empty.

'''def get_average(marks):
    total = sum(marks)
    return total//len(marks)
print(get_average([1, 5, 87, 45, 8, 8]))'''


#Write a function named setAlarm/set_alarm/set-alarm/setalarm (depending on language) which receives two parameters. The first parameter, employed, is true whenever you are employed and the second parameter, vacation is true whenever you are on vacation.
#The function should return true if you are employed and not on vacation (because these are the circumstances under which you need to set an alarm). It should return false otherwise. Examples:
'''
def set_alarm(employed, vacation):
    if employed == True and vacation == True:
        return False
    elif employed == True and vacation == False:
        return True
    elif employed == False and vacation == True:
        return False
    elif employed == False and vacation == False:
        return False'''


#You're writing code to control your town's traffic lights. You need a function to handle each change from green, to yellow, to red, and then to green again.
#Complete the function that takes a string as an argument representing the current state of the light and returns a string representing the state the light should change to.
#For example, when the input is green, output should be yellow.

'''def update_light(current):
    if current == 'green':
        return 'yellow'
    elif current == 'yellow':
        return 'red'
    else: return 'green'''


#You take your son to the forest to see the monkeys. You know that there are a certain number there (n), but your son is too young to just appreciate the full number, he has to start counting them from 1.
#As a good parent, you will sit and count with him. Given the number (n), populate an array with all numbers up to and including that number, but excluding zero.
#For example(Input --> Output):

#10 --> [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# 1 --> [1]


'''def monkey_count(n):
    monkey = []
    for i in range(1,n+1):
        monkey+=[i]
    return monkey
print(monkey_count(5))'''

#It's bonus time in the big city! The fatcats are rubbing their paws in anticipation... but who is going to make the most money?
#Build a function that takes in two arguments (salary, bonus). Salary will be an integer, and bonus a boolean.
#If bonus is true, the salary should be multiplied by 10. If bonus is false, the fatcat did not make enough money and must receive only his stated salary.
#Return the total figure the individual will receive as a string prefixed with £ (= "\u00A3", JS, Go, Java, Scala, and Julia), $ (C, C++, C#, Dart, Ruby, Clojure, Elixir, PHP, Python, Haskell, and Lua) or ¥ (Rust).

'''def bonus_time(salary, bonus):
    if bonus == True:
        return '$'+str(salary*10)
    else: return '$'+str(salary)
print(bonus_time(10000, False))'''


#Take an array and remove every second element from the array. Always keep the first element and start removing with the next element.
#Example:
#["Keep", "Remove", "Keep", "Remove", "Keep", ...] --> ["Keep", "Keep", "Keep", ...]
#None of the arrays will be empty, so you don't have to worry about that!

'''def remove_every_other(my_list):
    ''''''return my_list[::2]''''''

    counter = []
    for i in range(len(my_list)):
        if i % 2 == 0:
            counter.append(my_list[i])
    return counter
print(remove_every_other(['Hello', 'Goodbye', 'Hello Again']))'''


#You are given two interior angles (in degrees) of a triangle.
#Write a function to return the 3rd.
#Note: only positive integers will be tested.

'''def other_angle(a, b):
    return 180 - a - b'''


#The Story:
#Bob is working as a bus driver. However, he has become extremely popular amongst the city's residents. With so many passengers wanting to get aboard his bus, he sometimes has to face the problem of not enough space left on the bus! He wants you to write a simple program telling him if he will be able to fit all the passengers.
#Task Overview:
#You have to write a function that accepts three parameters:
#cap is the amount of people the bus can hold excluding the driver.
#on is the number of people on the bus excluding the driver.
#wait is the number of people waiting to get on to the bus excluding the driver.
#If there is enough space, return 0, and if there isn't, return the number of passengers he can't take.

'''def enough(cap, on, wait):
    people = cap-on
    if people<wait:
        return wait-people
    elif people>=wait:
        return 0'''






''''free_space = cap-on
if free_space >wait:
 return free_space-wait
elif free_space<wait:
return wait-free_space
elif free_space == wait:
return 0'''