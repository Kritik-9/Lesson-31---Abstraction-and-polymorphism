from abc import ABC, abstractmethod
class absclass(ABC):
    def print(self,x):
        print(f"Passed value:  {x}")
    @abstractmethod
    def task(self):
        pass
class testclass(absclass):
    def task(self):
        print("I am a task of test class.")
ob1 = testclass()
ob1.task()
ob1.print(100)