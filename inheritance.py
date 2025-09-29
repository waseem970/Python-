class Animal:
    def __init__(self,name):
        self.name=name
    def speak():
        print("Generic animal sound")

class Dog(Animal):
    def speak(self):
        print("woof")
    
# a=Animal("Dog")
# a.speak()
d= Dog("Bruno")
d.speak()