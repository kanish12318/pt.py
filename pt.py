class dad:
    def __init__(self,eye,aggressive):
        self.eye=eye
        self.aggressive=aggressive
    def display(self):
        print("your eye color is:",self.eye)
        print("you are aggresive:",self.aggressive)
class son(dad):
    def __init__(self,eyes,name,age,aggressive):
        self.name=name
        self.age=age
        dad.__init__(self,eyes,aggressive)
object=son("penguin",8,"blue", True)    
object.display()
from abc import ABC, abstractmethod
class animal(ABC):
    def move(self):
        pass
class human(animal):
    def move(self):
            print("i can walk and run")
class snake(animal):
    def move(self):
            print("i can crawl")
class dog(animal):
    def move(self):
            print("i can bark")
class lion(animal):
    def move(self):
            print("i can roar")
r=human()
r.move()
k=snake()
k.move()
r=dog()
r.move()
k=lion()
k.move()









