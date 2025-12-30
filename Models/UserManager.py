from Models.User import User

class UserManager:
    __user=[]
    
    @classmethod
    def adduser(cls, userobj):
        if isinstance(userobj, User):
            cls.__user.append(userobj)
            return True, "You have been successfully registered"
        else:
            return False, "Invalid User"

    @classmethod
    def FindUser(cls, mailId, pwd):
        for user in cls.__user:
            if user.MailId == mailId and user.Password == pwd:
                return user
        return None