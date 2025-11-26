class Notification:
    def get_notification(self):
        pass

class Instagram(Notification):
    def get_notification(self):
        print("Notification from instagram")

class facebook(Notification):
    def get_notification(self):
        print("Notification from facebook")

instagram=Instagram()
instagram.get_notification()

facebook=facebook()
facebook.get_notification()


