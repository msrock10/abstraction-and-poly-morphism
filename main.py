from abc import ABC, abstractmethod

class AbstractClass(ABC):
    def print(self,x):
        print("Passed value is: ", x)
    
    @abstractmethod
    def task(self):
        print("we are inside an abstract class")
    
class  test_class(AbstractClass):
    def task(self):
        print("we are inside the test_class task")

test_obj=test_class()
test_obj.task()
test_obj.print(100)