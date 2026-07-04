from abc import ABC, abstractmethod
class animal(ABC):
    @abstractmethod
    def move(self):
        pass
class human(animal):
    def move(self):
        print("I can run.")
class fish(animal):
    def move(self):
        print("I can swim.")
class bird(animal):
    def move(self):
        print("I can fly.")
class snake(animal):
    def move(self):
        print("I can slither.")
ob1 = human()
ob2 = fish()
ob3 = bird()
ob4 = snake()
for ob in (ob1,ob2,ob3,ob4):
    ob.move()
    print()