# n = int(input("Enter the term of Fibonacci that You Want: "))
#
# if n < 0:
#     print("Invalid Input!")
# elif n == 0:
#     print("0")
# else :
#     first , second = 0 , 1
#     for i in range(2 , n+1):
#         next_term= first + second
#         first = second
#         second = next_term
#
#     print(f"The Term at Position {n} is: {second}")
from unittest import result

# SMALLEST DIVISOR PROGRAM    :
# num = int(input("Enter an Integer Value to check for its Smallest Divisor(Should be Greater than 1): "))
# if num <= 1:
#     print("Invalid Input!")
# else :
#     divisor = 2
#     while divisor*divisor <= num:
#         if num % divisor == 0:
#             break
#         divisor += 1
#
#     if divisor*divisor > num:
#         divisor = num
#
#     print("Smallest Divisor is:",divisor)

# FINDING THE SQUARE ROOT OF A NUMBER:
# number = float(input("Enter a Non-negative Number: "))
#
# if number < 0:
#     print("Invalid Input!")
# elif number == 0:
#     print("0")
# else :
#     x = number
#     for i in range(10):
#         x = (x + number/x)/2
#     print("Approximate Square Root =",x)

# org_array = [100 , 70 , 60 , 29 , 169 , 56]
# print("The Original Array is:",org_array)
# k = int(input("Enter the Value of K: "))
# if k < 1 or k > len(org_array):
#     print("Invalid Input")
# else :
#     sorted_numbers = sorted(org_array)
#     kth_smallest = sorted_numbers[k-1]
#     print("The Sorted Array is:",sorted_numbers)
#     print("The kth Smallest Number is:",kth_smallest)

# words = ["apple","banana","avocado","berry","cat"]
# dictionary = {}
#
# for word in words:
#     letter = word[0]
#     if letter not in dictionary:
#         dictionary[letter] = []
#
#     dictionary[letter].append(word)
#
# print("The Final Result is:",dictionary)

# num = int(input("Enter the Your Number: "))
# reverse = 0
# while num > 0:
#     digit = num % 10
#     reverse = reverse*10 + digit
#     num = num // 10
#
# print("The Number in Reverse Order is:",reverse)

# Raising a Number to a Large Power.................
# base = int(input("Enter the Value of the Base: "))
# exponent = int(input("Enter the Value of the Exponent: "))
#
# if exponent < 0:
#     print("Enter only Valid Inputs")
# else :
#     result = 1
#     current_base = base
#     current_exponent = exponent
#
#     while current_exponent > 0:
#         if current_exponent % 2 == 1:
#             result *= current_base
#         current_base *= current_base
#
#         current_exponent //= 2
#
#     print(base,"raised to power of",exponent,"is:",result)

# tuple1 = tuple(map(int,input("Enter the First Tuple Elements: ").split()))
# tuple2 = tuple(map(int,input("Enter the Second Tuple Elements: ").split()))
# if set(tuple1) == set(tuple2):
#     print("Both Tuples Contain the Same Elements")
# else :
#     print("Both Tuples do not Contain the Same Elements")
#
# combined_tuple = tuple1 + tuple2
# unique_elements = []
#
# for element in combined_tuple:
#     if element not in unique_elements:
#         unique_elements.append(element)
#
# unique_tuple = tuple(unique_elements)
# print("Combined Tuple:",combined_tuple)
# print("Tuple after Removing Duplicates:",unique_tuple)

# def fact_num(number):
#     factorial = 1
#     for value in range(1 ,number+1):
#         factorial = value*factorial
#     return factorial
#
# number = int(input("Enter the Number Greater than 1 to Check for its Prime Factors: "))
# if number < 1:
#     print("Invalid Input!")
# else :
#     factors = []
#     divisor = 2
#     while divisor*divisor <= number :
#         while number % divisor == 0:
#             factors.append(divisor)
#             number //= divisor
#         divisor += 1
#
#     print("The Prime Factors are:",factors)

# seed = int(input("Enter the Seed: "))
# count = int(input("Enter how many Random Numbers You Want ?: "))
# a , c , m = 5 , 3 , 16
# value = seed
# for i in range(count):
#     value = (value*a + c)%m
#     print(value , end=" ")

# limit = int(input("Enter the Upper Limit:"))
# for i in range(2 , limit + 1):
#     divisor = 2
#     is_prime = True
#     while divisor*divisor <= i:
#         if i % divisor == 0:
#            is_prime = False
#            break
#         divisor += 1
#     if is_prime:
#         print(i , end= " ")

# name = input("Enter Your Name : ").lower()
# flipped_name = ""
# for word in range(len(name)-1,-1,-1):
#     flipped_name += name[word]
# print(flipped_name.title())
