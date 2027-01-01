class Movie:
    
    watchlist=[]
    Watched_movies = []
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
        Press 3 if you have watched the movie and want to capture details. (only for the movies in the watchlist)
        \n--> '''))

        if x==1:
            self.Watchlist2()
        elif x==2:
            self.Watchlist()
        elif x==3:
            self.Movie()
    
    def Watchlist(self):
        a=input("make your watchlist : ")    
        b=Movie.watchlist
        b.append(a)
        self.Menu()
    
    def Watchlist2(self):
        watch_list= Movie.watchlist
        print(watch_list)
        self.Menu()
    
    def Movie(self):
            Moviel= Movie.watchlist
            choose= input("choose your movie : ")
            if choose in Moviel:
                title = input("Please input your title : ")
                self.title = title
                year = int(input("Please input your year : "))
                self.year = year
                genre=input("Please input your genre : ")
                self.genre = genre
                self.status=True

                Movie.Watched_movies.append({
                                    "title":self.title,
                                    "year":self.year,
                                    "genre":self.genre,
                                    "status":self.status
                                    }
                                )
            
            else:
                print('''Give correct movie name.
                Format-> dhurandhar->Dhurandhar \n\n->
            ''')

            


Movie()



# watchlist = ["Dhurandhar" , "Inception" , "Baby's_day_out" , "Dhurandhar_2"]
# for i in watchlist:
#     a = Movie()
#     a.i()
