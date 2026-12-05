from payments import Payment

class Upi(Payment):

    def pay(self):
        print("paid through upi")