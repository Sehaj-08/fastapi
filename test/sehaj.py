def tempp(temp):
    if temp > 20:
        return "hot"
    else:
        return "cold"

def add(a , b):
    return a+b

class UserManager():
    def __init__(self):
        self.names = {}
    
    def add_user(self,username,email):
        if username in self.names:
            raise ValueError("User alreadyd exists")
        self.names[username] = email
        return True

    def get_user(self,username):
        return self.names.get(username)
    
class DataBase():
    def __init__(self):
        self.data = {}
    
    def add_data(self , user_id , name):
        if user_id in self.data:
            raise ValueError("User with this i already exists")
        self.data[user_id] = name
        return True
    
    def get_data(self,user_id):
        return self.data.get(user_id)
    
    def delete_data(self , user_id):
        if user_id in self.data:
            del self.data[user_id]
            
       