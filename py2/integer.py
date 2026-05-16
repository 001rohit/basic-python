# inputVal1 = int(input("Enter any number: "))

# if inputVal1%2==0:
#     print("Even number")
# else:    
#     print("odd number")


# a = int(input("Enter first number: "))
# b = int(input("Enter second number: "))
# c = int(input("Enter third number: "))

# if a >= b and a >= c:
#     print("Largest number is:", a)
# elif b >= a and b >= c:
#     print("Largest number is:", b)
# else:
#     print("Largest number is:", c)

# String reverse
# string1 = "ROHIT"
# print(string1[::-1])

# reverse number
# number1 =123

# num = int(input("Enter number: "))
# rev = 0

# while num > 0:
#     digit = num % 10
#     rev = rev * 10 + digit
#     num = num // 10

# print("Reverse number is:", rev)

# WAP to check palindrome number.✅
# name = "rohit"
# checkName=""

num=6
fact=1
for i in range(num,1,-1):
    fact*=i

print(fact)

print("hellow")

a=10
b=15
a,b = b,a
print(a,b)

# check prime number?
num=17
checkNum=True

if num<=1:
    checkNum = False
else :
    for i in range(2,num):
        if num%i==0:
            checkNum=False
            break

if checkNum:
    print("Prime number")
else:
    print("Not Prime number")


# WAP to print all prime numbers from 1 to N?

# n = int(input("Enter value of N: "))
# count =0
# for num in range(2, n + 1):
#     prime = True
#     count+=1

#     for i in range(2, num):
#         if num % i == 0:
#             prime = False
#             break

#     if prime:
#         print(num)
    
# print(count)

# WAP to print Fibonacci series.?
# n = int(input("Enter number of terms: "))

# a, b = 0, 1

# for i in range(n):
#     print(a, end=" ")
#     a, b = b, a + b

# WAP to find LCM of two numbers.
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

while b != 0:
    a, b = b, a % b

print("GCD/HCF =", a)