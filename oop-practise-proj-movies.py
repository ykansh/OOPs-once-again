class Movie:
    def __init__(self):
        self.title = ""
        self.genre = ""
        self.year = ""
        self.status = False

    def Dhurandhar(self):
        self.title="Dhurandhar"
        self.genre="Action"
        self.year = "jan-2026"
        self.status=False
    def Inception(self):
        self.title="Inception"
        self.genre="Sci-fi"
        self.year = "jan-2027"
        self.status=False
    def Babys_day_out(self):
        self.title="Baby's Day Out"
        self.genre="Fiction"
        self.year = "2010s"
        self.status=False
    def Dhurandhar_2(self):
        self.title="Dhurandhar:Revenge"
        self.genre="Action"
        self.year = "Mar-2026"
        self.status=False

Movie()



watchlist = ["Dhurandhar" , "Inception" , "Baby's_day_out" , "Dhurandhar_2"]
for i in watchlist:
    a = Movie()
    a.i()
