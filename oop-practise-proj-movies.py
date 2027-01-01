class Movie:
    
    watchlist=[]
    def __init__(self):
        self.title = ""
        self.genre = ""
        self.year = ""
        self.status = False
        self.Menu()

    def Menu(self):
        x = int(input(''' 
        Press 1 to see watch list
        Press 2 to add something to watchlist
        \n--> '''))

        if x==1:
            self.Watchlist2()
        elif x==2:
            self.Watchlist()
    
    def Watchlist(self):
        a=input("make your watchlist : ")    
        b=Movie.watchlist
        b.append(a)
        self.Menu()
    
    def Watchlist2(self):
        watch_list= Movie.watchlist
        print(watch_list)
        self.Menu()
    
    


Movie()



# watchlist = ["Dhurandhar" , "Inception" , "Baby's_day_out" , "Dhurandhar_2"]
# for i in watchlist:
#     a = Movie()
#     a.i()
