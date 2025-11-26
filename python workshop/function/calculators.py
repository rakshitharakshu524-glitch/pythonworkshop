def userInput():
    first_input=int(input("enter the first number:"))
    second_input=int(input("enter the second number"))
    return first_input,second_input

def add(a=0,b=0):
    return a+b
def sub(a=0,b=0):
    return a-b
def mul(a=0,b=0):
    return a*b
def div(a=0,b=0):
    return a/b

print("welcome to call")
while True:
    print("Select the choose:\n 1:Add\n 2:sub\n 3:mul\n 4:div\n 5:stop")
    choose=int(input("enter the choose:"))

    if choose==1:
        x,y=userInput()
        print(f"addition of two number:{add(x,y)}")
    elif choose == 2:
        x,y=userInput()
        print(f"substraction of two number:{sub(x,y)}")
    elif choose == 3:
        x,y=userInput()
        print(f"multiplication of two number:{mul(x,y)}")
    elif choose == 4:
        x,y=userInput()
        print(f"division of two number:{div(x,y)}")
    elif choose==5:
        print("thank you for using calculator")
        break

