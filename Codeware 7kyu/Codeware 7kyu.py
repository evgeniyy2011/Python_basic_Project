#Return the number (count) of vowels in the given string.
#We will consider a, e, i, o, u as vowels for this Kata (but not y).
#The input string will only consist of lower case letters and/or spaces.

'''def get_count(sentence):
    senten = 0
    for i in sentence:
        if i in 'aeiou':
            senten += 1
    return senten
print(get_count("zzzzaaavfxvbuuu"))'''
import math
from itertools import count
from operator import index
from os.path import split
from string import digits

'''Trolls are attacking your comment section!
A common way to deal with this situation is to remove all of the vowels from the trolls' comments, neutralizing the threat.
Your task is to write a function that takes a string and return a new string with all vowels removed.
For example, the string "This website is for losers LOL!" would become "Ths wbst s fr lsrs LL!".
Note: for this kata y isn't considered a vowel.'''

'''def disemvowel(string_):
    new_sentence = ""
    for i in string_:
        if i.lower() not in "aeiou":
            new_sentence += i
    return new_sentence
print(disemvowel("This website is for losers LOL!"))'''



#Welcome. In this kata, you are asked to square every digit of a number and concatenate them.
#For example, if we run 9119 through the function, 811181 will come out, because 92 is 81 and 12 is 1. (81-1-1-81)
#Example #2: An input of 765 will/should return 493625 because 72 is 49, 62 is 36, and 52 is 25. (49-36-25)
#Note: The function accepts an integer and returns an integer.
#Happy Coding!

'''def square_digits(num):
    counter = ''
    for i in str(num):
        counter+= str(int(i)**2)
    return int(counter)
print(square_digits(222))'''


#In this little assignment you are given a string of space separated numbers, and have to return the highest and lowest number.
#Examples
#high_and_low("1 2 3 4 5") # return "5 1"
#high_and_low("1 2 -3 4 5") # return "5 -3"
#high_and_low("1 9 3 4 -5") # return "9 -5"
#Notes
#All numbers are valid Int32, no need to validate them.
#There will always be at least one number in the input string.
#Output string must be two numbers separated by a single space, and highest number is first.

'''def high_and_low(numbers):
    new = list(map(int,numbers.split()))
    return str(max(new)) + ' ' + str(min(new))

print(high_and_low("8 3 -5 42 -1 0 0 -9 4 7 4 -4"))
'''

#Your task is to make a function that can take any non-negative integer as an argument and return it with its digits in descending order. Essentially, rearrange the digits to create the highest possible number.
#Examples:
#Input: 42145 Output: 54421
#Input: 145263 Output: 654321
#Input: 123456789 Output: 987654321

'''def descending_order(num):
    q=sorted(str(num), reverse=True)
    r = int("".join(q))
    print(type(r))
    return r
print(descending_order(19234556756789))'''

#In this kata you will create a function that takes a list of non-negative integers and strings and returns a new list with the strings filtered out.

'''def filter_list(l):
    sentence = []
    for i in l:
        if isinstance(i,int):
            sentence.append(i)
    return sentence
print(filter_list([1, 2, 'aasf', '1', '123', 123]))'''


#You are going to be given a non-empty string. Your job is to return the middle character(s) of the string.
#If the string's length is odd, return the middle character.
#If the string's length is even, return the middle 2 characters.

'''def get_middle(s):
    mid = len(s)//2
    if len(s) %2==0:
        return s[mid-1:mid+1]
    else: return s[mid]
print(get_middle("qwertyu"))'''


#A square of squares
#You like building blocks. You especially like building blocks that are squares. And what you even like more, is to arrange them into a square of square building blocks!
#However, sometimes, you can't arrange them into a square. Instead, you end up with an ordinary rectangle! Those blasted things! If you just had a way to know, whether you're currently working in vain… Wait! That's it! You just have to check if your number of building blocks is a perfect square.
#Task
#Given an integral number, determine if it's a square number:
#In mathematics, a square number or perfect square is an integer that is the square of an integer; in other words, it is the product of some integer with itself.
#The tests will always use some integral number, so don't worry about that in dynamic typed languages.

'''def is_square(n):
    if n<0:
        return False
    q = int(n**0.5)
    return q*q==n
print(is_square(6))

'''

#This time no story, no theory. The examples below show you how to write function accum:
#Examples:
#accum("abcd") -> "A-Bb-Ccc-Dddd"
#accum("RqaEzty") -> "R-Qq-Aaa-Eeee-Zzzzz-Tttttt-Yyyyyyy"
#accum("cwAt") -> "C-Ww-Aaa-Tttt"
#The parameter of accum is a string which includes only letters from a..z and A..Z.

'''def accum(st):
    counter = []
    for i, z in enumerate(st):
        #q = (i+1)*z
        q= z.upper()+z.lower()*i
        counter.append(q)
    return '-'.join(counter)

print(accum("ZpglnRxqenU"))'''

#An isogram is a word that has no repeating letters, consecutive or non-consecutive. Implement a function that determines whether a string that contains only letters is an isogram. Assume the empty string is an isogram. Ignore letter case.

'''def is_isogram(string):
    we = []
    for i in string:
        i = i.lower()
        if i in we:
            return False
        we.append(i)
    return True

print(is_isogram("Dermatoglyphics"))'''


#Check to see if a string has the same amount of 'x's and 'o's. The method must return a boolean and be case insensitive. The string can contain any char.

'''def xo(s):
    x_l=0
    o_n=0
    for i in s:
        i = i.lower()
        if i == 'x':
            x_l+=1
        elif i =='o':
            o_n+=1
    return x_l==o_n
print(xo("zpzpzxxoopp"))'''

'''def xo(s):
    s = s.lower()
    return s.count('x')==s.count('o')
print(xo("zpzpzxxopp"))'''


#Jaden Smith, the son of Will Smith, is the star of films such as The Karate Kid (2010) and After Earth (2013). Jaden is also known for some of his philosophy that he delivers via Twitter. When writing on Twitter, he is known for almost always capitalizing every word. For simplicity, you'll have to capitalize each word, check out how contractions are expected to be in the example below.
#Your task is to convert strings to how they would be written by Jaden Smith. The strings are actual quotes from Jaden Smith, but they are not capitalized in the same way he originally typed them.

'''def to_jaden_case(s):
    words = s.split()
    result = []
    for word in words:
        new_word = word.capitalize()
        result.append(new_word)
    return" ".join(result)
print(to_jaden_case("How can mirrors be real if our eyes aren't real"))'''


#Simple, given a string of words, return the length of the shortest word(s).
#String will never be empty and you do not need to account for different data types.

'''def find_short(s):
    word = s.split()
    ww=[]
    for i in word:
        ww.append(len(i))
    return min(ww)

print(find_short("bitcoin take over the world maybe who knows perhaps"))'''


'''Description:
Deoxyribonucleic acid (DNA) is a chemical found in the nucleus of cells and carries the "instructions" for the development and functioning of living organisms.
If you want to know more: http://en.wikipedia.org/wiki/DNA
In DNA strings, symbols "A" and "T" are complements of each other, as "C" and "G". Your function receives one side of the DNA (string, except for Haskell); you need to return the other complementary side. DNA strand is never empty or there is no DNA at all (again, except for Haskell).
More similar exercise are found here: http://rosalind.info/problems/list-view/ (source)
Example: (input --> output)
"ATTGC" --> "TAACG"
"GTAT" --> "CATA"'''

'''def DNA_strand(dna):
    laters = []
    for i in list(dna):
        if i == "A":
            laters.append("T")
        elif i == "C":
            laters.append("G")
        elif i == "G":
            laters.append("C")
        elif i == "T":
            laters.append("A")
    return str("".join(laters))
print(DNA_strand("AAAA"))'''

'''def DNA_strand(dna):
    new=""
    for i in dna:
        if i == 'A':
            new += "T"
        elif i == 'T':
            new += 'A'
        elif i == 'C':
            new += 'G'
        elif i == 'G':
            new += 'C'
    return new
print(DNA_strand("AAAA"))'''


#Usually when you buy something, you're asked whether your credit card number, phone number or answer to your most secret question is still correct. However, since someone could look over your shoulder, you don't want that shown on your screen. Instead, we mask it.
#Your task is to write a function maskify, which changes all but the last four characters into '#'.

'''
def maskify(cc):
    ww=len(cc)
    if ww <= 4:
        return cc
    return '#'*(ww - 4) + cc[-4:]

print(maskify('SF$SDfgsd2eA'))
'''


#Create a function that returns the sum of the two lowest positive numbers given an array of minimum 4 positive integers. No floats or non-positive integers will be passed.
#For example, when an array is passed like [19, 5, 42, 2, 77], the output should be 7.
#[10, 343445353, 3453445, 3453545353453] should return 3453455.

'''def sum_two_smallest_numbers(numbers):
    ww = sorted(numbers)
    return ww[0]+ww[1]

print(sum_two_smallest_numbers([25,42,12,18,22]))'''



#Given two integers a and b, which can be positive or negative, find the sum of all the integers between and including them and return it. If the two numbers are equal return a or b.
#Note: a and b are not ordered!

'''def get_sum(a,b):
    if a == b:
        return a or b
    ww = 0
    start = min(a,b)
    end = max(a,b)
    for i in range(start,end+1):
        ww+=i
    return ww

print(get_sum(0, -1))
'''


#Make a program that filters a list of strings and returns a list with only your friends name in it.
#If a name has exactly 4 letters in it, you can be sure that it has to be a friend of yours! Otherwise, you can be sure he's not...

'''def friend(x):
    new =[]
    for i in x:
        if len(i) == 4:
            new.append(i)
    return new

print(friend(["Ryan", "Kieran", "Mark",]))'''


#Complete the solution so that it returns true if the first argument(string) passed in ends with the 2nd argument (also a string).


'''def solution(text, ending):
    return text.endswith(ending)
print(solution( "samurai", "ai"))'''


#Take 2 strings s1 and s2 including only letters from a to z. Return a new sorted string (alphabetical ascending), the longest possible, containing distinct letters - each taken only once - coming from s1 or s2.

'''def longest(a1, a2):
    ww = []
    for i in a1:
        if i not in ww:
            ww.append(i)
    for q in a2:
        if q not in ww:
            ww.append(q)
    return str("".join(sorted(ww)))

    #return ''.join(sorted(set(a1+a2)))

print(longest("aretheyhere", "yestheyarehere"))'''



#The Western Suburbs Croquet Club has two categories of membership, Senior and Open. They would like your help with an application form that will tell prospective members which category they will be placed.
#To be a senior, a member must be at least 55 years old and have a handicap greater than 7. In this croquet club, handicaps range from -2 to +26; the better the player the lower the handicap.
#Input
#Input will consist of a list of pairs. Each pair contains information for a single potential member. Information consists of an integer for the person's age and an integer for the person's handicap.
#Output
#Output will consist of a list of string values (in Haskell and C: Open or Senior) stating whether the respective member is to be placed in the senior or open category.

'''def open_or_senior(data):
    ww = []
    for i in data:
        if i[0]>= 55 and i[1]>7:
            ww.append('Senior')
        else: ww.append('Open')
    return ww

print(open_or_senior([(45, 12),(55,21),(19, -2),(104, 20)]))'''



#You might know some pretty large perfect squares. But what about the NEXT one?
#Complete the findNextSquare method that finds the next integral perfect square after the one passed as a parameter. Recall that an integral perfect square is an integer n such that sqrt(n) is also an integer.
#If the argument is itself not a perfect square then return either -1 or an empty value like None or null, depending on your language. You may assume the argument is non-negative.

'''import math
def find_next_square(sq):

    root = math.sqrt(sq)
    if root*root == sq:
        return 

print(find_next_square(121))'''


#In a factory a printer prints labels for boxes. For one kind of boxes the printer has to use colors which, for the sake of simplicity, are named with letters from a to m.
#The colors used by the printer are recorded in a control string. For example a "good" control string would be aaabbbbhaijjjm meaning that the printer used three times color a, four times color b, one time color h then one time color a...
#Sometimes there are problems: lack of colors, technical malfunction and a "bad" control string is produced e.g. aaaxbbbbyyhwawiwjjjwwm with letters not from a to m.
#You have to write a function printer_error which given a string will return the error rate of the printer as a string representing a rational whose numerator is the number of errors and the denominator the length of the control string. Don't reduce this fraction to a simpler expression.
#The string has a length greater or equal to one and contains only letters from ato z.


'''def printer_error(s):
    new = sorted(s)
    errors = 0

    for i in s:
        if i>"m":
            errors += 1
    return str(errors) + '/' + str(len(s))
print(printer_error("aaaaaaaaaaaaaaaabbbbbbbbbbbbbbbbbbmmmmmmmmmmmmmmmmmmmxyz"))'''


#Implement a function that adds two numbers together and returns their sum in binary. The conversion can be done before, or after the addition.
#The binary number returned should be a string.
#Examples:(Input1, Input2 --> Output (explanation)))

'''def add_binary(a,b):
    return bin(a + b)[2:]
print(add_binary(1,1))
'''


#ATM machines allow 4 or 6 digit PIN codes and PIN codes cannot contain anything but exactly 4 digits or exactly 6 digits.
#If the function is passed a valid PIN string, return true, else return false.

'''def validate_pin(pin):
    if pin.isdigit():
        if len(pin)==4 or len(pin)==6:
            return True
        else: return False
    else: return False
print(validate_pin("-12345"))'''


#In a small town the population is p0 = 1000 at the beginning of a year. The population regularly increases by 2 percent per year and moreover 50 new inhabitants per year come to live in the town. How many years does the town need to see its population greater than or equal to p = 1200 inhabitants?

'''def nb_year(p0, percent, aug, p):
    year = 0
    new_percent = percent/100
    while p0<p:
        p0=int(p0+p0*new_percent+aug)
        year+=1
    return year

print(nb_year(1500, 5, 100, 5000))'''


#Implement a function that accepts 3 integer values a, b, c. The function should return true if a triangle can be built with the sides of given length and false in any other case.
#(In this case, all triangles must have surface greater than 0 to be accepted).
'''
def is_triangle(a, b, c):
    if a+b >c and b+c > a and c+a >b:
        return True
    else: return False

print(is_triangle(1,2,2))'''


#Given the triangle of consecutive odd numbers:
#             1
#          3     5
#       7     9    11
#   13    15    17    19
#21    23    25    27    29
#...
#Calculate the sum of the numbers in the nth row of this triangle (starting at index 1) e.g.: (Input --> Output)
#1 -->  1
#2 --> 3 + 5 = 8

'''def row_sum_odd_numbers(n):
    return n**3
print(row_sum_odd_numbers(5))'''

#Given an array of ones and zeroes, convert the equivalent binary value to an integer.
#Eg: [0, 0, 0, 1] is treated as 0001 which is the binary representation of


'''def binary_array_to_number(arr):
    new = 0
    for i in arr:
        new= new*2+i
    return new


print(binary_array_to_number([1,1,1,1]))'''


#There is a bus moving in the city which takes and drops some people at each bus stop.
#You are provided with a list (or array) of integer pairs. Elements of each pair represent the number of people that get on the bus (the first item) and the number of people that get off the bus (the second item) at a bus stop.
#Your task is to return the number of people who are still on the bus after the last bus stop (after the last array). Even though it is the last bus stop, the bus might not be empty and some people might still be inside the bus, they are probably sleeping there :D
#Take a look on the test cases.
#Please keep in mind that the test cases ensure that the number of people in the bus is always >= 0. So the returned integer can't be negative.
#The second value in the first pair in the array is 0, since the bus is empty in the first bus stop.

'''def number(bus_stops):
    inside = []
    outside = []
    for i in bus_stops:
        inside.append(i[0])
        outside.append(i[1])
    return sum(inside)-sum(outside)

print(number([[10,0],[3,5],[5,8]]))'''

#Complete the function that accepts a string parameter, and reverses each word in the string. All spaces in the string should be retained.

'''def reverse_words(text):
    ww = []
    for i in text.split(' '):
        ww.append(i[::-1])
    return ' '.join(ww)
print(reverse_words( 'double  spaced  words '))'''


#Given a list of integers, determine whether the sum of its elements is odd or even.
#Give your answer as a string matching "odd" or "even".
#If the input array is empty consider it as: [0] (array with a zero).

'''def odd_or_even(arr):
    if sum(arr)%2 == 0:
        return "even"
    else: return "odd"

print(odd_or_even([1023, 1, 2]))
'''

''''def divisors(integer):
    counter = []
    for i in range(2, integer):
        if integer % i == 0:
            counter.append(i)
    if not counter :
        return str(integer) + " is prime"
    return counter
print(divisors(13))'''


#Your task is to write a function which returns the n-th term of the following series, which is the sum of the first n terms of the sequence (n is the input parameter).

'''def series_sum(n):
    counter = 0
    for i in range(n):
        counter += 1 / (1 + 3*i)
    return f'{counter:.2f}'
print(series_sum(3))'''


#The museum of incredibly dull things
'''def remove_smallest(numbers):
    new = numbers.copy()
    if new:
        new.remove(min(new))
    return new

print(remove_smallest([1, 2, 3, 4, 5]))'''


#Your team is writing a fancy new text editor and you've been tasked with implementing the line numbering.
#Write a function which takes a list of strings and returns each line prepended by the correct number.
#The numbering starts at 1. The format is n: string. Notice the colon and space in between.

'''def number(lines):
    new = []
    for index, value in enumerate(lines,1):
        new.append(f'{index}:{value}')
    return new
print(number(["a", "b", "c"]))'''


#Write a function that returns both the minimum and maximum number of the given list/array.

'''def min_max(lst):
    return [min(lst),max(lst)]
print(min_max([1,2,3,4,5]))'''


#You are given an odd-length array of integers, in which all of them are the same, except for one single number.
#Complete the method which accepts such an array, and returns that single different number.
#The input array will always be valid! (odd-length >= 3)

'''def stray(arr):
    for i in arr:
        if arr.count(i) == 1:
            return i
print(stray([1, 1, 1, 1, 1, 1, 2]))'''


#In this kata you get the start number and the end number of a region and should return the count of all numbers except numbers with a 5 in it. The start and the end number are both inclusive!


'''def dont_give_me_five(start,end):
    counter = []
    for i in range(start, end+1):
        if '5' not in str(i):
            counter.append(i)
    return len(counter)
print(dont_give_me_five(5,30))'''

#Count the number of divisors of a positive integer n.
#Random tests go up to n = 500000, but fixed tests go higher.

'''def divisors(n):
    counter = []
    for i in range(1,n+1):
        if n % i ==0:
            counter.append(i)
    return len(counter)
print(divisors(12))'''


#Write a function that takes an array of strings as an argument and returns a sorted array containing the same strings, ordered from shortest to longest.

'''def sort_by_length(arr):
    ww= []
    for i in arr:
        ww.append(i)
    return sorted(ww, key=len)

print(sort_by_length(["i", "tvbhubuo", "beg", "ffflife"]))'''


#Mr. Scrooge has a sum of money 'P' that he wants to invest. Before he does, he wants to know how many years 'Y' this sum 'P' has to be kept in the bank in order for it to amount to a desired sum of money 'D'.
#The sum is kept for 'Y' years in the bank where interest 'I' is paid yearly. After paying taxes 'T' for the year the new sum is re-invested.
#Note to Tax: not the invested principal is taxed, but only the year's accrued interest

'''def calculate_years(principal, interest, tax, desired):
    years = 0
    while principal<desired:
        profit= principal*interest
        nalog = profit * tax
        principal= principal+(profit-nalog)
        years +=1
    return years
print(calculate_years(1000,0.01625,0.18,1200))'''


#Given two numbers and an arithmetic operator (the name of it, as a string), return the result of the two numbers having that operator used on them.
#a and b will both be positive integers, and a will always be the first number in the operation, and b always the second.
#The four operators are "add", "subtract", "divide", "multiply".
#A few examples:(Input1, Input2, Input3 --> Output)

'''def arithmetic(a, b, operator):
    dic = {
        "add":a+b,
        "subtract":a-b,
        "divide":a/b,
        "multiply":a*b
    }
    return dic[operator]
print(arithmetic(8, 2, "subtract"))'''


#Your task is to split the chocolate bar of given dimension n x m into small squares. Each square is of size 1x1 and unbreakable. Implement a function that will return minimum number of breaks needed.
#For example if you are given a chocolate bar of size 2 x 1 you can split it to single squares in just one break, but for size 3 x 1 you must do two breaks.
#If input data is invalid you should return 0 (as in no breaks are needed if we do not have any chocolate to split). Input will always be a non-negative integer.


'''def break_chocolate(n, m):
    if n or m >1:
        w = (n*m)-1
        return w
    else:  return 0

print(break_chocolate(5,5))
'''

#Take an integer n (n >= 0) and a digit d (0 <= d <= 9) as an integer.
#Square all numbers k (0 <= k <= n) between 0 and n.
#Count the numbers of digits d used in the writing of all the k**2.
#Implement the function taking n and d as parameters and returning this count.

'''def nb_dig(n, d):
    total = 0
    for i in range(n+1):
        total+= str(i**2).count(str(d))
    return total
print(nb_dig(5750, 0))'''



#Finish the solution so that it sorts the passed in array of numbers. If the function passes in an empty array or null/nil value then it should return an empty array.

'''def solution(nums):
    if not nums:
        return []
    else: return sorted(nums)

print(solution([1,5,3,6]))'''



#As a part of this Kata, you need to create a function that when provided with a triplet, returns the index of the numerical element that lies between the other two elements.
#The input to the function will be an array of three distinct numbers (Haskell: a tuple).


'''def gimme(input_array):
    q = sorted(input_array)
    middle = q[1]
    return input_array.index(middle)
print(gimme([2, 3, 1]))'''



#Your task is to write a function which returns the sum of a sequence of integers.
#The sequence is defined by 3 non-negative values: begin, end, step.
#If begin value is greater than the end, your function should return 0. If end is not the result of an integer number of steps, then don't add it to the sum. See the 4th example below.


'''def sequence_sum(begin_number, end_number, step):
    counter=0
    for i in range(begin_number,end_number+1,step):
        counter+=i
    return counter
print(sequence_sum(2, 24, 22))'''


#Given an integer as input, can you round it to the next (meaning, "greater than or equal") multiple of 5?

'''
def round_to_next5(n):
   if n%5==0:
       return n
   else: return (5 - (n%5))+n
print(round_to_next5(12))'''


#An anagram is the result of rearranging the letters of a word to produce a new word (see wikipedia).
#Note: anagrams are case insensitive
#Complete the function to return true if the two arguments given are anagrams of each other; return false otherwise.


'''def is_anagram(test, original):
    return sorted(test.lower()) == sorted(original.lower())
print(is_anagram("foefet", "toffee"))'''


#Complete the function/method so that it returns the url with anything after the anchor (#) removed.

'''def remove_url_anchor(url):
    return url.split("#")[0]

print(remove_url_anchor("www.codewars.com#about"))'''


#Write a function that takes a single non-empty string of only lowercase and uppercase ascii letters (word) as its argument, and returns an ordered list containing the indices of all capital (uppercase) letters in the string.


'''def capitals(word):
    q = []
    for index, letter in enumerate(word):
        if letter.isupper():
            q.append(index)
    return q

print(capitals('CodEWaRs'))'''



#You will be given an array and a limit value. You must check that all values in the array are below or equal to the limit value. If they are, return true. Else, return false.
#You can assume all values in the array are numbers.

'''def small_enough(array, limit):
    if max(array)>limit:
        return False
    elif min(array)<=limit:
        return True

print(small_enough([78, 117, 110, 99, 104, 117, 107, 115] ,100))'''



#Create a function that returns the name of the winner in a fight between two fighters.
#Each fighter takes turns attacking the other and whoever kills the other first is victorious. Death is defined as having health <= 0.
#Each fighter will be a Fighter object/instance. See the Fighter class below in your chosen language.
#Both health and damagePerAttack (damage_per_attack for python) will be integers larger than 0. You can mutate the Fighter objects.
#Your function also receives a third argument, a string, with the name of the fighter that attacks first.


'''def declare_winner(fighter1, fighter2, first_attacker):
    # определяем кто будет первым бить
    if fighter1.name != first_attacker:
        fighter1, fighter2 = fighter2, fighter1
    while fighter1.health > 0 and fighter2.health >0:
        fighter2.health -= fighter1.damage_per_attack
        if fighter2.health <= 0:
            return fighter1.name
        fighter2,fighter1= fighter1,fighter2


print(declare_winner(("Lew", 10, 2),("Harry", 5, 4), "Lew"))'''




#Write a function which takes a number as input and returns the sum of the absolute value of each of the number's decimal digits.


'''def sum_digits(number):
    q= 0
    for i in str(abs(number)):
        q+= int(i)
    return q

print(sum_digits(-800000009))'''

'''def sum_digits(number):
    r = 0
    for i in str(number):
        if i.isdigit():
            r+=int(i)
    return r


print(sum_digits(-50005))'''


#Given a string str, reverse it and omit all non-alphabetic characters.

'''def reverse_letter(st):
    y = []
    for i in st:
        if i.isalpha():
            y.append(i)
    return "".join(reversed(y))

print(reverse_letter("krish21an"))'''




#The two oldest ages function/method needs to be completed. It should take an array of numbers as its argument and return the two highest numbers within the array. The returned value should be an array in the format [second oldest age,  oldest age].
#The order of the numbers passed in could be any order. The array will always include at least 2 items. If there are two or more oldest age, then return both of them in array format.

'''def two_oldest_ages(ages):
    new = sorted(ages)
    q = []
    for i in new[::-1]:
        q.append(i)
    return [q[0],q[1]]
print(two_oldest_ages([1, 5, 87, 45, 8, 8]))'''



'''def two_oldest_ages(ages):
    return sorted(ages)[-2::]

print(two_oldest_ages([1, 5, 87, 45, 8, 8]))'''



#The first input array is the key to the correct answers to an exam, like ["a", "a", "b", "d"]. The second one contains a student's submitted answers.
#The two arrays are not empty and are the same length. Return the score for this array of answers, giving +4 for each correct answer, -1 for each incorrect answer, and +0 for each blank answer, represented as an empty string (in C the space character is used).
#If the score < 0, return 0.


'''
def check_exam(arr1,arr2):
    result = 0
    for i in range(len(arr1)):
        if arr1[i] == arr2[i]:
            result+=4
        elif arr2[i]== "":
            result+=0
        elif arr2[i] != arr1[i]:
            result-=1
    if result <0:
        result =0
    return result


print(check_exam(["a", "a", "b", "c"], ["a", "a", "b", "c"]))'''



#In this Kata, you will be given a string that may have mixed uppercase and lowercase letters and your task is to convert that string to either lowercase only or uppercase only based on:
#make as few changes as possible.
#if the string contains equal number of uppercase and lowercase letters, convert the string to lowercase.


'''def solve(s):
    upper = 0
    lower = 0

    for i in s:
        if i.islower():
            lower+=1
        else: upper+=1
    if lower<upper:
        return s.upper()
    elif lower>=upper:
        return s.lower()

print(solve("Code"))'''



#Given a Divisor and a Bound , Find the largest integer N , Such That ,


'''def max_multiple(divisor, bound):
    for i in range(bound, 0, -1):
            if i%divisor==0:
                return i

print(max_multiple(37,200))

'''


#n mathematics, the factorial of a non-negative integer n, denoted by n!, is the product of all positive integers less than or equal to n. For example: 5! = 5 * 4 * 3 * 2 * 1 = 120. By convention the value of 0! is 1.
#Write a function to calculate factorial for a given input. If input is below 0 or above 12 throw an exception of type ArgumentOutOfRangeException (C#) or IllegalArgumentException (Java) or RangeException (PHP) or throw a RangeError (JavaScript) or ValueError (Python) or return -1 (C).
#More details about factorial can be found here.


'''def factorial(n):
    q=1
    if n > 12 or n<0:
        raise ValueError("zzzzz")
    if n==0:
        q=1
    for i in range(1,n+1):
        q =q * i
    return q
print(factorial(-1))'''



#Given a list of digits, return the smallest number that could be formed from these digits, using the digits only once (ignore duplicates). Only positive integers in the range of 1 to 9 will be passed to the function.


'''def min_value(digits):
    return int("".join(map(str,sorted(set(digits)))))

print(min_value([1, 9, 3, 1, 7, 4, 6, 6, 7]))'''



#Given a string, capitalize the letters that occupy even indexes and odd indexes separately, and return as shown below. Index 0 will be considered even.
#For example, capitalize("abcdef") = ['AbCdEf', 'aBcDeF']. See test cases for more examples.
#The input will be a lowercase string with no spaces.

'''def capitalize(s):
    q = ""
    w = ''
    for a,b in enumerate(s):
        if a%2 == 0:
           q = q + b.upper()
        elif a%2 !=0:
            q= q+b

    for z,x in enumerate(s):
        if z%2 != 0:
           w = w + x.upper()
        elif z%2 ==0:
            w= w+x
    return [q,w]

print(capitalize("abcdef"))'''


#Given a 2D ( nested ) list ( array, vector, .. ) of size m * n, your task is to find the sum of the minimum values in each row.


'''def sum_of_minimums(numbers):
    z = 0
    for i in range(len(numbers)):
        z+=min(numbers[i])
    return z

print(sum_of_minimums([ [11,12,14,54], [67,89,90,56], [7,9,4,3], [9,8,6,7]]))'''


#Challenge:
#Given a two-dimensional array of integers, return the flattened version of the array with all the integers in the sorted (ascending) order.
#Example:
#Given [[3, 2, 1], [4, 6, 5], [], [9, 7, 8]], your function should return [1, 2, 3, 4, 5, 6, 7, 8, 9].


'''def flatten_and_sort(array):
    q = []
    for i in range(len(array)):
        for w in array[i]:
            q.append(w)
    return sorted(q)

print(flatten_and_sort([[], [1]]))'''



#In this Kata, your function receives an array of integers as input. Your task is to determine whether the numbers are in ascending order. An array is said to be in ascending order if there are no two adjacent integers where the left integer exceeds the right integer in value.
#For the purposes of this Kata, you may assume that all inputs are valid, i.e. arrays containing only integers.
#Note that an array of 0 or 1 integer(s) is automatically considered to be sorted in ascending order since all (zero) adjacent pairs of integers satisfy the condition that the left integer does not exceed the right integer in value.

'''def in_asc_order(arr):
    if arr == sorted(arr):
        return True
    else: return False

print(in_asc_order([1,4,13,97,508,1047,20058]))'''


#In this kata you should simply determine, whether a given year is a leap year or not. In case you don't know the rules, here they are:
#Years divisible by 4 are leap years,
#but years divisible by 100 are not leap years,
#but years divisible by 400 are leap years.
#Tested years are in range 1600 ≤ year ≤ 4000.

'''def is_leap_year(year):
    if 1600 <= year <= 4000:
        if year % 4 ==0 and year % 100 != 0:
            return True
        elif year % 400 == 0:
            return True
        elif year % 100 == 0:
            return False
        else: return False
    else: return False

print(is_leap_year(1821))'''



#Several people are standing in a row divided into two teams. The first person goes into team 1, the second goes into team 2, the third goes into team 1, and so on.

'''def row_weights(array):
    z = []
    x = []
    for q,w in enumerate(array):
        if q%2 == 0:
            z.append(w)
        else: x.append(w)
    return sum(z),sum(x)
    print(row_weights([39,84,74,18,59,72,35,61]))
    '''




'''def solution(digits):
    vvv = 0
    for i in range(len(digits)-4):
        bbb = int(digits[i:i+5])
        if vvv<bbb:
            vvv=bbb
    return vvv

print(solution('1234567898765'))'''



#Your task is to write function factorial.

'''def factorial(n):
    xxx=1
    for i in range(n+1):
        if i>0:
            xxx=xxx*i
    return xxx

print(factorial(7))'''

'''from math import factorial'''
'''def factorial(n):
    return math.factorial(n)
print(factorial(5))'''



#Write a function called checkCoupon which verifies that a coupon code is valid and not expired.
#A coupon is no more valid on the day AFTER the expiration date. All dates will be passed as strings in this format: "MONTH DATE, YEAR".
'''import datetime
def check_coupon(entered_code, correct_code, current_date, expiration_date):
    if entered_code == correct_code:
        return(datetime.datetime.strptime(current_date,'%B %d, %Y') <= datetime.datetime.strptime(expiration_date,'%B %d, %Y'))
    return False


print(check_coupon("123", "123", "July 9, 2015", "July 9, 2015"))
'''



#Your task is to remove all duplicate words from a string, leaving only single (first) words entries.
#Example:
#Input:
#'alpha beta beta gamma gamma gamma delta alpha beta beta gamma gamma gamma delta'
#Output:
#'alpha beta gamma delta'

'''def remove_duplicate_words(s):
    f = s.split()
    w = []
    for i in f:
        if i not in w:
            w.append(i)
    return " ".join(w)

print(remove_duplicate_words("alpha beta beta gamma gamma gamma delta alpha beta beta gamma gamma gamma delta"))
'''


#If　a = 1, b = 2, c = 3 ... z = 26
#Then l + o + v + e = 54
##and f + r + i + e + n + d + s + h + i + p = 108
#So friendship is twice as strong as love :-)
#Your task is to write a function which calculates the value of a word based off the sum of the alphabet positions of its characters.
#The input will always be made of only lowercase letters and will never be empty.


'''def words_to_marks(s):
    q=0
    for i in s:
        q+=ord(i)-96
    return q

print(words_to_marks('attitude'))'''


#Find the total sum of internal angles (in degrees) in an n-sided simple polygon. N will be greater than 2.

'''def angle(n):
    return (n-2)*180

print(angle(4))'''



#You will be given an array of objects (hashes in ruby) representing data about developers who have signed up to attend the coding meetup that you are organising for the first time.
#Your task is to return the number of JavaScript developers coming from Europe.


'''def count_developers(lst):
  coun = 0
  for i in lst:
    if i['continent'] == 'Europe' and i['language'] == 'JavaScript':
        coun+=1
  return coun
lst1 = [
    {
        'firstName': 'Noah',
        'lastName': 'M.',
        'country': 'Switzerland',
        'continent': 'Europe',
        'language': 'JavaScript'
    },
    {
        'firstName': 'Maia',
        'lastName': 'S.',
        'country': 'Tahiti',
        'continent': 'Oceania',
        'language': 'JavaScript'
    },
    {
        'firstName': 'Shufen',
        'lastName': 'L.',
        'country': 'Taiwan',
        'continent': 'Asia',
        'language': 'HTML'
    },
    {
        'firstName': 'Sumayah',
        'lastName': 'M.',
        'country': 'Tajikistan',
        'continent': 'Asia',
        'language': 'CSS'
    }
]
print(count_developers(lst1))'''

#You are given two arrays a1 and a2 of strings. Each string is composed with letters from a to z. Let x be any string in the first array and y be any string in the second array.
#Find max(abs(length(x) − length(y)))
#If a1 and/or a2 are empty return -1 in each language except in Haskell (F#) where you will return Nothing (None).

'''def mxdiflg(a1, a2):
    spisok=[]
    if not a1 or not a2:
        return -1
    for i in a1:
        for q in a2:
            s =abs(len(i)-len(q))
            spisok.append(s)
    return max(spisok)

a1 = []
a2 = ["bbbaaayddqbbrrrv"]

print(mxdiflg(a1,a2))'''



#Given a sequence of numbers, find the largest pair sum in the sequence.
#For example
#[10, 14, 2, 23, 19] -->  42 (= 23 + 19)
#[99, 2, 2, 23, 19]  --> 122 (= 99 + 23)
#Input sequence contains minimum two elements and every element is an integer.

'''def largest_pair_sum(numbers):
    q = sorted(numbers)
    q =  q[-2:]
    return sum(q)

print(largest_pair_sum([10,14,2,23,19]))'''


# Write a small function that returns the values of an array that are not odd.
# All values in the array will be integers. Return the good values in the order they are given.


# def no_odds(values):
#     counter = []
#     for i in values:
#         if i %2 ==0:
#             counter.append(i)
#     return counter
# print(no_odds([1, 3, 5, 7, 9]))



# Complete the method which accepts an array of integers, and returns one of the following:
# "yes, ascending" - if the numbers in the array are sorted in an ascending order
# "yes, descending" - if the numbers in the array are sorted in a descending order
# "no" - otherwise
# The order does not have to be strict: a sorted array can contain consecutive duplicates, e.g. [1, 1, 2, 3] is sorted in ascending order.
# It is guaranteed that there will always be a unique valid answer. More precisely:
# there will be no arrays with less than 2 elements
# there will be no arrays where all elements are equal



# def is_sorted_and_how(arr):
#     if arr == sorted(arr):
#         return "yes, ascending"
#     if arr == sorted(arr, reverse=True):
#         return "yes, descending"
#     else: return "No"
# print(is_sorted_and_how([1, 2]))


# Given an array of numbers, return a new array of length number containing the last even numbers from the original array (in the same order). The original array will be not empty and will contain at least "number" even numbers.
# For example:
# ([1, 2, 3, 4, 5, 6, 7, 8, 9], 3) => [4, 6, 8]
# ([-22, 5, 3, 11, 26, -6, -7, -8, -9, -8, 26], 2) => [-8, 26]
# ([6, -25, 3, 7, 5, 5, 7, -3, 23], 1) => [6]


# def even_numbers(arr,n):
#     counter = []
#     for i in arr[::-1]:
#         if i %2 ==0:
#             if len(counter) <= n-1:
#                 counter.append(i)
#     return list(reversed(counter))
#
# print(even_numbers([1, 2, 3, 4, 5, 6, 7, 8, 9], 3))



# Introduction
# There is a war and nobody knows - the alphabet war!
# There are two groups of hostile letters. The tension between left side letters and right side letters was too high and the war began.
# Task
# Write a function that accepts fight string consists of only small letters and return who wins the fight. When the left side wins return Left side wins!, when the right side wins return Right side wins!, in other case return Let's fight again!.

# def alphabet_war(fight):
#     winer_left=0
#     # winer_right=0
#     dict_left = {
#     'w' : 4,
#     'p': 3,
#     'b': 2,
#     's': 1,
#     }
#     dict_right = {
#     'm' :4,
#     'q': 3,
#     'd': 2,
#     'z': 1,
#     }
#     for i in fight:
#         if i in dict_left:
#             winer_left+=dict_left[i]
#         elif i in dict_right:
#             winer_left-=dict_right[i]
#     print(winer_left)
#     if winer_left>0:
#         return "Left side wins!"
#     elif winer_left<0:
#         return "Right side wins!"
#     else: return "Let's fight again!"
# print(alphabet_war("ziiii"))My grandfather always predicted how old people would get, and right before he passed away he revealed his secret!




# In honor of my grandfather's memory we will write a function using his formula!
# Take a list of ages when each of your great-grandparent died.
# Multiply each number by itself.
# Add them all together.
# Take the square root of the result.
# Divide by two.

# def predict_age(age_1, age_2, age_3, age_4, age_5, age_6, age_7, age_8):
#     counter=0
#     for i in (age_1, age_2, age_3, age_4, age_5, age_6, age_7, age_8):
#         counter+= i**2
#     return int((counter**0.5)//2)
# print(predict_age(65,60,75,55,60,63,64,45))



# Task
# Given an array of integers , Find the maximum product obtained from multiplying 2 adjacent numbers in the array. Note that the array size is at least 2 and consists a mixture of positive, negative integers and also zeroes.

# def adjacent_element_product(array):
#     counter = 0
#     v = []
#
#     for i in range(len(array)-1):
#         counter+=1
#         v.append(array[i]*array[counter])
#     return max(v)
#
# print(adjacent_element_product([9, 5, 10, 2, 24, -1, -48]))












# Given an array of integers , Find the maximum product obtained from multiplying 2 adjacent numbers in the array. Note that the array size is at least 2 and consists a mixture of positive, negative integers and also zeroes.


# def adjacent_element_product(array):
#     counter = []
#     for i in range(len(array)-1):
#         counter.append(array[i]*array[i+1])
#     return max(counter)
#
# print(adjacent_element_product([9, 5, 10, 2, 24, -1, -48]))






# Determine the total number of digits in the integer (n>=0) given as input to the function. For example, 9 is a single digit, 66 has 2 digits and 128685 has 6 digits. Be careful to avoid overflows/underflows.
# All inputs will be valid.

# def digits(n):
#     counter = []
#     for i in str(n):
#         counter.append(i)
#     return len(counter)
# print(digits(9876543210))




# Your car is old, it breaks easily. The shock absorbers are gone and you think it can handle about 15 more bumps before it dies totally.
# Unfortunately for you, your drive is very bumpy! Given a string showing either flat road (_) or bumps (n). If you are able to reach home safely by encountering 15 bumps or less, return Woohoo!, otherwise return Car Dead


# def bumps(road):
#     counter = []
#     for i in road:
#         if "n" in i:
#             counter.append(i)
#     if len(counter) <=15:
#         return "Woohoo!"
#     else: return "Car Dead"
# print(bumps("__nn_nnnn__n_n___n____nn__nnn"))




# Return an array containing the numbers from 1 to N, where N is the parametered value.

# def fizzbuzz(n):
#     counter = []
#     for i in range(n+1):
#         if i%3 != 0 and i%5 !=0:
#             counter.append(i)
#         elif i%3 == 0 and i%5 ==0:
#             counter.append("FizzBuzz")
#         elif i%5 == 0:
#             counter.append("Buzz")
#         elif i%3 == 0:
#             counter.append("Fizz")
#         elif index(n)<1:
#             counter.append(n)
#     return counter[1::]
# print(fizzbuzz(30))


# Write a function that takes a positive integer n, sums all the cubed values from 1 to n (inclusive), and returns that sum.
# Assume that the input n will always be a positive integer.

# def sum_cubes(n):
#     suma = 0
#     for i in range(n+1):
#         suma+= i**3
#     return suma
# print(sum_cubes(10))





# Write a method that takes one argument as name and then greets that name, capitalized and ends with an exclamation point.
# Example:
# "riley" --> "Hello Riley!"
# "JACK"  --> "Hello Jack!"

# def greet(name):
#     return f'Hello {name.capitalize()}!'
# print(greet('molly'))



# We want to know the index of the vowels in a given word, for example, there are two vowels in the word super (the second and fourth letters).
# So given a string "super", we should return a list of [2, 4].

# def vowel_indices(word):
#     counter=[]
#     for z,x  in enumerate(word):
#         if x in "aeiouyAEIOUY":
#             counter.append(z+1)
#     return counter
#
# print(vowel_indices("apple"))


# Find the number with the most digits.
# If two numbers in the argument array have the same number of digits, return the first one in the array.


# def find_longest(arr):
#     counter = arr[0]
#     max_len = 0
#     for x in arr:
#         if len(str(x))>max_len:
#             max_len = len(str(x))
#             counter = x
#     return counter
# print(find_longest([2, 12548121840769071, 12730689115675513, 475, 977058, 48135, 7676414963, 4208318, 56975187762, 6659583323, 6967664, 749487, 9648413089856, 70, 10334638344438, 952212, 43330218835202040412, 84033803617413133, 1692080422, 14, 64, 52365841, 311503943413924, 1990208, 8024, 4690401088712283, 46406467978621324, 9601852964, 9423454608761244426, 9208321, 604513252074824, 93, 1666528, 173487, 4212, 14441102233426645]))




# Complete the function power_of_two/powerOfTwo (or equivalent, depending on your language) that determines if a given non-negative integer is a power of two. From the corresponding Wikipedia entry:


# def power_of_two(x):
#     result=x/2
#     while result !=1.0:
#         result=result/2
#         print(result)
#
#     if result == 1:
#         return True
#     else:return False
#
# print(power_of_two(15))




# def power_of_two(x):
#     if x == 0:
#         return False
#     while x%2==0:
#         x = x // 2
#     return x==1
#
# print(power_of_two(8))



# Triangular numbers are so called because of the equilateral triangular shape that they occupy when laid out as dots. i.e.

# def triangular(n):
#     counter = 0
#     if n<=0:
#         return 0
#     for i in range(n+1):
#         counter+=i
#     return counter
# print(triangular(9))



# Given an array of integers , Find the minimum sum which is obtained from summing each Two integers product .

# def min_sum(arr):
#     new_list = arr
#     counter = 0
#     while arr:
#         counter+= max(arr)*min(arr)
#         arr.remove(max(arr))
#         arr.remove(min(arr))
#     return counter
#
# print(min_sum([12,6,10,26,3,24]))



# I will give you an integer. Give me back a shape that is as long and wide as the integer. The integer will be a whole number between 1 and 50.

# def generate_shape(n):
#     counter = ""
#     for i in range(n-1):
#         counter += n*"+"+'\n'
#     return counter.rstrip()
# print(generate_shape(8))



# This program tests the life of an evaporator containing a gas.
# We know the content of the evaporator (content in ml), the percentage of foam or gas lost every day (evap_per_day) and the threshold (threshold) in percentage beyond which the evaporator is no longer useful. All numbers are strictly positive.
# The program reports the nth day (as an integer) on which the evaporator will be out of use.


# def evaporator(content, evap_per_day, threshold):
#     days = 0
#     limit = content * threshold / 100  # переводим % в мл
#     while content > limit:
#         content *= (1 - evap_per_day / 100)
#         days += 1
#     return days
# print(evaporator(10,10,5))


# Some really funny web dev gave you a sequence of numbers from his API response as an sequence of strings
# You need to cast the whole array to the correct type.
# Create the function that takes as a parameter a sequence of numbers represented as strings and outputs a sequence of numbers.
# ie:["1", "2", "3"] to [1, 2, 3]
# Note that you can receive floats as well.

# def to_float_array(arr):
#     counter = []
#     for i in arr:
#         counter.append(float(i))
#     return counter
# print(to_float_array(["1", "2.2", "3.3"]))



# Given a number, write a function to output its reverse digits. (e.g. given 123 the answer is 321)
# Numbers should preserve their sign; i.e. a negative number should still be negative when reversed.


# def reverse_number(n):
#     counter = str(n)
#     if '-' in counter:
#         new = "".join(list(reversed(counter[1::])))
#         return int(f'-{new}')
#     else: return int("".join(list(reversed(counter))))
# print(reverse_number(-234))



# Write a function partlist that gives all the ways to divide a list (an array) of at least two elements into two non-empty parts.
# Each two non empty parts will be in a pair (or an array for languages without tuples or a structin C - C: see Examples test Cases - )
# Each part will be in a string
# Elements of a pair must be in the same order as in the original array.


# def partlist(arr):
#     counter = []
#     for i in range(1,len(arr)):
#         left = " ".join(arr[:i:])
#         right = " ".join(arr[i::])
#         counter.append((left,right))
#     return counter
# print(partlist(["I", "wish", "I", "hadn't", "come"]))


# Happy Holidays fellow Code Warriors!
# Santa's senior gift organizer Elf developed a way to represent up to 26 gifts by assigning a unique alphabetical character to each gift. After each gift was assigned a character, the gift organizer Elf then joined the characters to form the gift ordering code.
# Santa asked his organizer to order the characters in alphabetical order, but the Elf fell asleep from consuming too much hot chocolate and candy canes! Can you help him out?


# def sort_gift_code(code):
#     return "".join((sorted(code)))
#
# print(sort_gift_code('pqksuvy'))


# Given a string made up of letters a, b, and/or c, switch the position of letters a and b (change a to b and vice versa). Leave any incidence of c untouched.
# Example:
# 'acb' --> 'bca'
# 'aabacbaa' --> 'bbabcabb'

# def switcheroo(s):
#     new = ''
#     for i in s:
#         if i == "a":
#             new+="b"
#         elif i == 'b':
#             new+= "a"
#         else: new += i
#     return new
# print(switcheroo('ccccccc'))




# Given a mixed array of number and string representations of integers, add up the non-string integers and subtract the total of the string integers.


# def div_con(x):
#     new = 0
#     stroka =0
#     for i in x:
#         if type(i) == int:
#             new+=i
#         elif type(i) == str:
#             stroka+=int(i)
#     return (new-stroka)
# print(div_con([9, 3, '7', '3']))



#
# Two red beads are placed between every two blue beads. There are N blue beads. After looking at the arrangement below work out the number of red beads.
# @ @@ @ @@ @ @@ @ @@ @ @@ @
# Implement a function returning the number of red beads.
# If there are less than 2 blue beads return 0.


# def count_red_beads(n):
#     if n<2:
#         return 0
#     else: return (n-1)*2
# print(count_red_beads(3))



# # Your task is to return a number from a string.
# def filter_string(st):
#     new = ""
#     for i in st:
#         if i.isdigit():
#             new+=i
#     return int(new)
#
# print(filter_string("aa 112 3dd"))




# This kata is the first of a sequence of four about "Squared Strings".
# You are given a string of n lines, each substring being n characters long: For example:
# s = "abcd\nefgh\nijkl\nmnop"
# We will study some transformations of this square of strings.


# def vert_mirror(strng):
#     new = strng.split('\n')
#     new2 = []
#     for i in new:
#         new2.append(i[::-1])
#     return '\n'.join(new2)
#
# def hor_mirror(strng):
#     new = strng.split('\n')
#     return '\n'.join(new[::-1])
#
#
# print(vert_mirror("hSgdHQ\nHnDMao\nClNNxX\niRvxxH\nbqTVvA\nwvSyRu"))
# print(hor_mirror("lVHt\nJVhv\nCSbg\nyeCt"))




# Your task is to return the sum of Triangular Numbers up-to-and-including the nth Triangular Number.
# Triangular Number: "any of the series of numbers (1, 3, 6, 10, 15, etc.) obtained by continued summation of the natural numbers 1, 2, 3, 4, 5, etc."

def sum_triangular_numbers(n):
    if n <= 0:
        return 0
    counter = 1
    counter_two = 0
    for i in range(n+1):
        new = i+1
        for q in range(new):
           counter_two +=q
    return counter_two

print(sum_triangular_numbers(943))