from animal import Animal

class Dog(Animal):

    def sound(self):
        print("Dog barks")
        super().sound()