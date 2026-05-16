
def Sum():
    num1= int(input("Enter first number: "))
    num2= int(input("Enter second number: "))
    sum = num1+num2
    print(f"{num1} + {num2} = {sum}")

def Sub():
    num1= int(input("Enter first number: "))
    num2= int(input("Enter second number: "))
    sub = num1-num2
    print(f"{num1} - {num2} = {sub}")

def Multi():
    num1= int(input("Enter first number: "))
    num2= int(input("Enter second number: "))
    multi = num1*num2
    print(f"{num1} + {num2} = {multi}")

def Devi():
    num1= int(input("Enter first number: "))
    num2= int(input("Enter second number: "))
    devi = num1/num2
    print(f"{num1} + {num2} = {devi}")

num=6

while num>=6:
    print("Sum")
    print("Sub")
    print("Multi")
    print("Devi")

    val1 = int(input("Enter your choice: "))

    if val1 ==1:
        Sum()
    elif val1 ==2:
        Sub()
    elif val1 ==3:
        Multi()
    elif val1 ==4:
        Devi()
    elif val1>=6:
        break

print("program is over")

