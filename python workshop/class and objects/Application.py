class Application:
    def __init__(self,application_name,categary,company,app_size,no_of_users,ratings):
        self.application_name=application_name
        self.categary=categary
        self.company=company
        self.app_size=app_size
        self.no_of_users=no_of_users
        self.ratings=ratings

    def signup(self):
        print(f"Signup done ,{self.application_name}")

    def login(self):
        print(f"Welcome to {self.application_name}")

    def logout(self):
        print("thank you for using")

    def display_details(self):
        print("\n---- Application Details ----")
        print(f"Application Name : {self.application_name}")
        print(f"Category         : {self.catogary}")
        print(f"Company          : {self.company}")
        print(f"App Size (MB)    : {self.app_size}")
        print(f"No. of Users     : {self.no_of_users}")
        print(f"Ratings          : {self.ratings}")
        print("------------------------------")



class Application:
    def _init_(self, Application_name, category, company, app_size, no_of_users, ratings):
        self.Application_name = Application_name
        self.categary = categary
        self.company = company
        self.app_size = app_size
        self.no_of_users = no_of_users
        self.ratings = ratings

    def signup(self):
        print(f"Signup done,{self.Application_name}")

    def login(self):
        print(f"Welcome to application,{self.Application_name}")

    def logout(self):
        print("Successfully logged out")
app1=Application(application_name:"facebook",category:"socialmedia")

app2 = Application("facebook", "social Media",
                   "meta", 45.47, 100, 4.4)

app3 = Application("whatsapp", "social Media",
                   "meta", 45.47, 100, 4.4)


app1.signup()
app1.login()
app1.show_details()
app1.logout()

app2.signup()
app2.login()
app2.show_details()
app2.logout()

app3.signup()
app3.login()
app3.show_details()
app3.logout()



