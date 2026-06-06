# Types of loops 
# for(for specific condition)
# while(for any given condition)

# a = range(1,101,1)
# for i in a:
#     print(i)


# a = range(50,121,1)
# for i in a:
#     print(i)

# a = range(-10,31,1)
# for i in a:
#     print(i)

# a = range(10,-21,-1)
# for i in a:
#     print(i)

# for z in range(20,126,1):
#     print(z)


# for i in range(100,-1,-1):
#     print(i)

# for i in range(5,51,5):
#     print(i)


# for i in range(7,71,7):
#     print(i)


# n = int(input("enter table you want to print :"))

# for i in range(n,(n*10)+1,n):
#     print(i)


# for i in range(11):
#     print(i)

# for i in range(1,11):
#     if i == 3:
#         break
#     print(i*10)


# for i in range(1,11):
#     if i == 3  or i == 6:
#         continue
#     print(i*10)

# for i in range(1,11):
#     if i == 8:
#         break
      
#     print(i*10)

# else:
#     print("i  will run")


# n = int(input("enter a number:"))
# for i in range(n):
#     print("hello world")


# n = int(input("enter your no.:"))
# for i in range(1,n+1):
#     print(i)


# n = int(input("enter a number:"))
# for i in range(n,0,-1):
#     print(i)


# n = int(input("enter your no.:"))
# for i in range(1,11):
#     print(f"{n} x {i} = {n*i}")


# n = int(input("enter your no.:"))
# sum = 0
# for i in range(1,n+1):
#     sum = sum + i

# print(sum)


# n = int(input("enter your no.:"))

# fact = 1
# for i in range(1,n+1):
#     fact =  fact * i
# print(fact)


# for i in range(1,11):
#     print(i * 2)

# n = int(input("enter your table: "))

# for i in range(1,11):
#     print(i * n)

# n = int(input("enter your number: "))
# Even_sum = 0
# for i in range(1, n+1):
#  if i%2==0:
#     Even_sum = Even_sum + i
# else:
#     pass
# print(Even_sum)

# grade = int(input("enter your grade: "))

# if grade>=80 and grade<=100:
#     print("grade A")
# elif grade>=60 and grade<= 79:
#     print("grade B")
# else:
#     print("fail")


# num = int(input("enter your num"))
# if num%3==0 and num %5==0:
#     print("yes")
# else:
#      print("no")


# num = 1054
# sum = 0

# while num > 0:
#     digit = num % 10
#     sum += digit
#     num = num // 10
# print(sum)

# num = 1054%10
# num2 = 1054//10
# print(num)
# print(num2)


#count even and odd numbers within a range(1,51)

# even = 0
# odd = 0
# for i in range(1,51):
#     if i%2==0:
#         even = even + 1
#     else:
#         odd = odd + 1

# print(f"count of even numbers are{even}")
# print(f"count of odd numbers are{odd}")

#count of vowels from a string s="hello sherry"
# s ="hello sherry"
# count = 0
# for i in s:
#     if i in "aeiouAEIOU":
#         count = count + 1
# print(f"count of vowels in s is {count}")

#you have a range from 1 to 20 you just have to print numbers that are only divisible by both 3 and 5

# for i in range(1, 21):
#     if i%3==0 and i%5==0:
#         print(i)

# count number of factors..
# prime numbers - factors -1 and number itself
 

# count = 0
# num = 2
# for i in range(1, num+1):
#     if num%i == 0:
#         count+=1

# if count == 2:
#     print(f"{num } is a prime number")
# else:
#     print(f"{num}is not a prime number")

# sum = 0
# num = int(input("enter a number: "))
# for i in range(1,num+1):
#     if num % i == 0:
#         sum = sum + i
# print(sum)

# while Loop

# i = 0
# while i<11:
#     if i == 5:
#         break
#     print(i)
    # i = i+1

# num = 1054
# while num> 0:
#     print(num % 10)
#     num = num // 10
#     print("num is ",num)

# num = 1054
# sum = 0
# while num > 0:
#     last = num %10
#     sum = sum + last
#     num = num // 10
#     print("num is", sum)

# num =  121
# copy = num
# reverse = 0

# while num > 0:
#     last = num % 10
#     reverse = reverse * 10 + last
#     num = num // 10

# if copy == reverse:
#     print(f"{copy} is a palindrome number")
# else:
#     print(f"{copy} is not a palindrome number")

# def pallindrome(str):
#     reverse = str[::-1]
#     if str == reverse:
#         print(f'{str}is a pallindrome')
#     else:
#         print(f'{str} is a not pallindrome')
# pallindrome("madam")
