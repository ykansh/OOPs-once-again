#creating an interface like facebook 

class Facebook:

    def __init__(self):
        self.name = "default"
        self.username=""
        self.password=""
        self.loggedin= False
        self.menu()

    def menu(self):
        a= input("""how would you like to proceed 
        
        1) press 1 to sign up 
        2) press 2 to sign in 
        3) press 3 to write a post 
        4) press 4 to message a friend 
        5) press any key to exit
        """
        )

        if a=="1":
            self.signup()
        elif a=="2":
            self.signin()
        elif a=="3":
            self.wr_a_post()
        elif a=="4":
            self.mess_a_friend()
        else:
            exit()
    
    def menu_2(self):
        a= input("""how would you like to proceed 
            
             
            1) press 1 to sign in 
            2) press 2 to write a post 
            3) press 3 to message a friend 
            4) press any key to exit
            """
            )
    
        if a=="1":
            self.signin()
        elif a=="2":
            self.wr_a_post()
        elif a=="3":
            self.mess_a_friend()     
        else:
            exit()

    def menu_3(self):
            a= input("""how would you like to proceed 
                
                 
                1) press 1 to write a post 
                2) press 2 to message a friend 
                3) press any key to exit 
                 
                """
                )
        
            if a=="1":
                self.wr_a_post()
            elif a=="2":
                self.mess_a_friend()     
            else:
                exit()
                   
    def signup(self):
        b = input("write your username: ")
        self.username = b
        c = input("enter your password: ")
        self.password = c
        print("you have signed up successfully")
        self.menu_2()
    
    def signin(self):
        d = input("give your username: ")
        e = input("give your password: ")
        if self.username==d and self.password==e:
            print("you are successfully signed in.")
        elif self.username!=d and self.password==e:
            print("One of the credentials is incorrect.")
        elif self.username==d and self.password!=e:
                    print("One of the credentials is incorrect.")
        else:
            print("incorrect")
        self.loggedin=True
        self.menu_3()

    def wr_a_post(self):
        title = input("")
        story = input("")
        print("your post has been published")
        print(f"{title}/n {story}")
        self.menu_3()
    
    def mess_a_friend(self):
        message = input("write your message")
        send_to = input("send message to: ")
        print("message sent successfully")
        
z = Facebook()
