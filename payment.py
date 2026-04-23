from abc import ABC, abstractmethod

class Payment(ABC):
    @abstractmethod
    def pay(self, money):
        pass

class GooglePay(Payment):
    def pay(self, money):
        print(f"{money} paid successfully via GooglePay")

class PhonePay(Payment):
    def pay(self, money):
        print(f"{money} paid successfully via PhonePay")