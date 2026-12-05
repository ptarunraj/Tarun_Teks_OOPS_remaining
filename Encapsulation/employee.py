class Employee:


    # Constructor

    def __init__(self):
        self.__salary = 0

    # getter function -  to read private variables

    def getSalary(self):
        return self.__salary

    # setter function - to set new value to private variable

    def setSalary(self,salary):
        self.__salary = salary