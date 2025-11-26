class Application:
    def _init_(self, Application_name, category, company, app_size, no_of_users, ratings):
        self.Application_name = Application_name
        self.category = category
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

    def show_details(self):
        print(" Application Details")
        print(f"Name: {self.Application_name}")
        print(f"Category: {self.category}")
        print(f"Company: {self.company}")
        print(f"App Size: {self.app_size}")
        print(f"No. of Users: {self.no_of_users}")
        print(f"Ratings: {self.ratings}")
        print("--------------------------------")
app1=Application("instagram","social Media",
                  "meta",45.47,100,4.4)

app2 = Application("facebook", "social Media",
                   "meta", 45.47, 100, 4.4)

app3 = Application("snapchat", "social Media",
                   "meta", 45.47, 100, 4.4)

app4 = Application("whatsapp", "social Media",
                   "meta", 45.47, 100, 4.4)


app1.show_details()
app2.show_details()
app3.show_details()
app4.show_details()