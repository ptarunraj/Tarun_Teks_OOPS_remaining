'''

Abstraction

Abstraction is the process of hiding implementation details abd showing essential features to

the user.


An abstract class cannot be instantiated (you cannot create its object). It is used as a blue print for other

classes.

Abstract method has only a declaration. The child class must provide its implementation.

'''

from upi import Upi

payway = Upi()

payway.pay()