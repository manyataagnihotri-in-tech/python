# age = 19
# name = "manyata"
# print("hello your name is",name,"and your age is",age)
# print(f"hello my name is {name} and my age is {age}")

#you have to convert the data type while taking the inputs
# age =int(input("enter your age :"))
# name = input("enter your name :")
# print(f" your name is {name} your age after 6 years will be {age + 6}")
# print(type(age)

# take input of rate , time , principal and
#calculate the simple interest

#arithmatic operators
# ( +, -, *, /, //, **, %)

# print(12//5)#this will convert every value to integer
# print(2**3)#power of anything

# r = float(input("enter the rate: "))
# t = float(input("enter the time: "))
# p = int(input("enter the principal: "))

# SI = p*r*t/100
# print(f"your simple interest will be {SI}")


# p = int(input("enter the principal: "))
# t = float(input("enter the time: "))
# r = float(input ("enter the rate: "))

# ci = p*(1+r/100)**t - p
# print(f"your compound interest will be{ci}")

#comparision operators

#( == , != , < , > , <= , >= )
# a = 12
# b = 30
# print(a == b)

# print(20 != 20)
# print(12 < 90)
# print(80 > 40)
# print(12 >= 12)

#logical operators

# ( and , or , not)

# and operation
#all the opratiopns must be true if even one of the operations is false inwill give false result
# print(12 == 12 and 40 >30)
# print(12 == 12 and 40>30 and 40 != 67 and 40 == 40 and 23>20)

#or operation
#if all are false i will provide false but if even pne operators is true i will provide true
# print( 12 != 12 or 34<20 or 12 == 12)


#not operator
# i will  convert true or false and false to true 
# print(not 20==20)

# print((12 == 12 and 34 != 56)) and (not bool("hello") or 45 != 30)

#assignment operators

# a = 1

# a *= 1
# a *= 2
# a *= 3
# a *= 4
# a *= 5
# print(a)


# age = int(input("enter your age :"))

# if age >= 18:
#     print("you can vote")
# else:
#     print("you cannot vote")

# money = int(input("mummy paise do :"))

# if money == 10:
#     print("mai ja rahi chips khane ")

# elif money == 50:
#     print(" mai rahi kinderjoy khane")

# elif money == 100:
#     print("mai ja rahi pizza khane")

# else:
#     print("mai ja rahi kapde karidne")


# a  = int(input("enter  1st number:"))
# b = int(input("enter 2nd  number: "))

# if a > b:
#     print(f"{a} is greater then {b}")
# elif b  > a:
#     print(f"{b} is greater then {a}")
# else:
#     print("both are same ")


# gender = input("enter your gender(M,F) :")

# if gender == "M" or gender == "m":
#     print("good morning sir")
# elif gen == "F" or gender == "f":
#     print("good morning mam")
# else:
#     print("gender not defined")

# number = int(input("enter your number: "))

# if number % 2 == 0:
#     print("your number is even")
# else:
#     print("your number is odd ")

# name = input("tell your name :")
# age = int(input("tell your age :"))

# if age>=18:
#     print(f"hello{name} you are a valid voter")
# else:
#     print(f"hello {name} you are not avalid voter you can vote after {18 - age} years ")

#leap year

# year = int(input("tell your year :"))

# if year % 100 == 0 and year % 400 == 0:
#     print(" it is a leap year")
# elif year % 100 != 0 and year % 4 == 0:
#     print(" it is a leap year")
# else:
#     print("it is not a leap year")


# temperature ladder

# temp = float(input("tell your temperature :"))

# if temp >= -5 and temp<=10:
#     print("freezing cold")
# elif temp >= 10 and temp <= 25:
#     print("pleasant")
# elif temp >=26 and temp <= 40:
#     print("hot")
# elif temp >= 41 and temp <= 60:
#     print("very hot")
# else:
#     print( "invalid temp")


# a = int(input("enter your first num"))
# b = int(input("enter your second num"))
# c = int(input("enter your third num"))

# if a == b and b == c and a == c:
#     print(" all are equal ")
# elif a == b or b == c or a == c:
#     print(" two are equal")
# else:
#     print("none of them are equal")


# char = input("give me an alphabet : ")
 
# if char == "a"or char == "e" or char == "i" or char == "o"or char == "u":
#     print("your char is vowel")
# else:
#     print("your char is consonant")

# char = input("give me an alphabet : ")
# if char in "AEIOUaeiou":
#     print("your char is vowel")
# else:
#     print("your char is consonant")
    