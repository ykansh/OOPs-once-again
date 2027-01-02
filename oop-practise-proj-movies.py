'''
made by myself everything.
simple one this is moving to intermediate.

'''
class Movie:
    
    watchlist=[]
    Watched_movies = []
    def __init__(self):
        self.title = ""
        self.genre = ""
        self.year = int
        self.status = False
        self.Menu()

    def Menu(self):
        x = int(input(''' 
        Press 1 to see watch list
        Press 2 to add something to watchlist
        Press 3 if you have watched the movie and want to capture details. (only for the movies in the watchlist)
        Press 4 Get the list of the movies that you have watched.
        Press 5 Get a movie removed from watchlist.
        \n--> '''))

        if x==1:
            self.Watchlist2()
        elif x==2:
            self.Watchlist()
        elif x==3:
            self.Movie()
        elif x==4:
            self.get_watched_movies()
        elif x==5:
            self.remove_a_movie()
    
    
    def Watchlist(self):
        a=input("make your watchlist : ")    
        b=Movie.watchlist
        a = a.strip().lower()
        if a not in b:
            b.append(a)
        else:
            print("dulicates not alllowed")
        self.Menu()
    
    def Watchlist2(self):
        watch_list= Movie.watchlist
        print(watch_list)
        self.Menu()
    
    def Movie(self):
        Watchedl=Movie.Watched_movies
        Moviel= Movie.watchlist
        choose= input("choose your movie : ")
        try:
            if choose in Moviel:
                title = input("Please input your title : ").strip().lower()
                self.title = title
                year = int(input("Please input your year : "))
                self.year = year
                genre=input("Please input your genre : ").strip().lower()
                self.genre = genre
                self.status=True
                if title=="" or genre=="":    
                    print("share all details.")
                else:
                    if title not in [movie["title"] for movie in Watchedl]:        #for movie in Watchedl:
                        Movie.Watched_movies.append({                              #    print(movie["title"])
                                            "title":self.title,                   #just this asked by gpt
                                            "year":self.year,
                                            "genre":self.genre,
                                            "status":self.status
                                            }
                                        )
                    else:
                        print("Duplicate it is!")
            else:
                print('''Give correct movie name.
                Format-> dhurandhar->Dhurandhar \n\n->
            ''')
        except ValueError:
            print("Gotta write year too lil bro.")        
        self.Menu()
    
    
    def get_watched_movies(self):
        print(Movie.Watched_movies)
        self.Menu()

    def remove_a_movie(self):
        i = (input("Name a movie to be removed"))
        moviel=Movie.watchlist
        if i in moviel:
            Movie.watchlist.remove(i)
        else:
            print("Movie not found to remove :\n--->>> ")
        self.Menu()

Movie()




# watchlist = ["Dhurandhar" , "Inception" , "Baby's_day_out" , "Dhurandhar_2"]
# for i in watchlist:
#     a = Movie()
#     a.i()
