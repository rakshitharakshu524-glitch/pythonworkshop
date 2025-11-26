user_name=input("enter your username:")
if(user_name=="user"):
    print("username is valid")
    password=input("enter password:")
    if(password=="user@123"):
        print("login successfull")
    else:
        print("login unsuccessfull")
else:
    print("username is not valid")

