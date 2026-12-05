class Bank:

    def __init__(self,amount):
        self.__amount = amount

    def deposit(self,amount):
        self.__amount += amount

    def withdraw(self,amount):
        self.__amount -= amount

    def balance(self):
        return self.__amount

