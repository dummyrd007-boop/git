from abc import ABC, abstractmethod
class Vehicle(ABC):
    def __init__(self):
        pass
        
    @abstractmethod    
    def start(self):
        pass

class Car(Vehicle):
    def start(self):
        print("turn on vehicle")

obj =Car()
obj.start()

'''
turn on vehicle
'''
