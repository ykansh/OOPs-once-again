# Inheritence: mainly based on inheritence.
class GrandParents:
    def __init__(self,name):
        self.name = name
        self.TellStory()
    def TellStory(self):
        print(f"{self.name} tells a story")

class Parents(GrandParents):
    def work(self):
        print(f"{self.name} is telling the story")

class Child(Parents):
    def listen(self):
        print(f"we are listening stories from {self.name}")

y = Child("Ansh")
y.work()
y.TellStory()
y.listen()

#Hierarchiel Inheritence
#Diamond
#Hybrid
#very simple all three just different structres.




