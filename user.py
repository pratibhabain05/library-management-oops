class User:

    def __init__(self,name,user_id):
        self.name = name
        self.user_id= user_id

    def show(self):
        print("name:",self.name)
        print("user_id:", self.user_id)

if __name__ == "__main__":


    u1 = User("pratibha", 9390) 

    u1.show()