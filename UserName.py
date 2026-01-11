class UserAccount:
    def __init__(self, username, password, email):
        if len(password) < 6:
            raise ValueError("كلمة المرور يجب أن تكون 6 أحرف على الأقل")
        if "@" not in email:
            raise ValueError("البريد الإلكتروني غير صالح")
        
        self.username = username
        self.email = email
        self.__password = password
        self.active = True

    def check_password(self, password):
        return self.__password == password

    def change_password(self, old, new):
        if self.check_password(old):
            if len(new) >= 6:
                self.__password = new
                print("تم تغيير كلمة المرور بنجاح")
            else:
                print("كلمة المرور الجديدة يجب أن تكون 6 أحرف على الأقل")
        else:
            print("كلمة المرور القديمة غير صحيحة")

    def activate(self):
        self.active = True
        print("تم تفعيل الحساب")

    def deactivate(self):
        self.active = False
        print("تم إيقاف الحساب")

    def get_info(self):
        return {
            "username": self.username,
            "email": self.email,
            "active": self.active
        }



try:
    user = UserAccount("Hussein", "781973566", "hussein@email.com")
    print(user.get_info())
    user.change_password("781973566", "newpass781973566")
    print(user.check_password("newpass781973566"))  # True
    user.deactivate()
    print(user.get_info())
except ValueError as e:
    print(e)