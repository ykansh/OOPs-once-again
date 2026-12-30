class Monday:
    def __init__(self):
        print("Today is Back-Bicep-Abs day")
    
    def Bicep(self):
        print("1) Incline Dumbell Curls ->3 set \n2)Standing Dumbell curls ->3 set \n3)Cable-Curls ->3 set")

    def Back(self):
        print("1)Pull-Ups ->4 set \n2)Seated Cable Rows ->3 set \n3)Lat Pulldown ->3 set")

    def Abs(self):
        print("1)Cable Crunches ->4 set \n2)hanging leg raises ->3 set")

class Tuesday:
    def __init__(self):
        print("Today is Legs-Shoulders day.")

    def legs(self):
        print("1) Machine ->3 set \n2)Dumbell Strech (Virat Kohli) ->3 set \n3)Machine Up - Machine down ->3 set \n4)Squats ->3 set ")

    def shoulders(self):
        print("1) Cable Lateral raise ->3 set \n2)Dumbell Lateral Raise ->3 set \n3)Overhead Raise Bar ->3 set")

class Wednesday:
    def __init__(self):
        print("Today is Chest-Tricep day")

    def chest(self):
        print("1) Incline Dumbell press ->3 set \n2)Flat Bench press ->3 set \n3)Cable Fly ->3 set \n4)Machine Chest press ->3 set")

    def triceps(self):
        print("1) Overhead Cable Extension ->3 set \n2)Tricep pushdown ->3 set \n3)Skull Crushers ->3 set \n4)Dips ->3 set ")

class Thrusday(Monday):
    def __init__(self):
        Monday.__init__(self)

class Friday(Tuesday):
    def __init__(self):
        super().__init__()

class Saturday(Wednesday):
    def __init__(self):
        Wednesday.__init__(self)

input = (input("What's the day today?\nAnswer:")).strip().lower()
if input == "monday":
    Monday()
elif input == "tuesday":
    Tuesday()
elif input == "wednesday":
    Wednesday()
elif input == "thrusday":
    Thrusday()
elif input == "friday":
    Friday()
elif input == "saturday":
    Saturday()
else:
    print("please write in a correct format")
