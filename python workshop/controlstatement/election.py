age=int(input("enter ur age"))
def vote(age):
    if(age>18):
        print("your eligible to vote")
    elif(age<18):
        print(" not your eligible to vote")

 vote(age)