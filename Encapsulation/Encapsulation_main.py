'''
Encapsulation is the process of wrapping data (variables) and methods(functions) into a single unit (class)

while restricting direct access to the data.


Advantages:

1) Protects data.
2) Prevents unauthorized access.
3) Improves Security.
4) Makes code easy to maintain.
5) Controls how data is modified.

private (__) variables: private variables are accessedwithin the class using getters and setters.


'''

from bank import Bank
from employee import Employee

# e = Employee()

# #print(e.__salary) // gives error as it is a private variable

# salary = e.getSalary()

# print(salary)

# e.setSalary(60000)

# updatedSalary = e.getSalary()

# print(updatedSalary)


ba = Bank(1000)

print(ba.balance())

ba.deposit(10000)

print(ba.balance())

ba.withdraw(2500)

print(ba.balance())


