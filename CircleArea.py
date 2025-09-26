import math

class Circle:
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius * self.radius

# Example usage:
my_circle = Circle(5)
print("Area of the circle:", my_circle.area())


###method 2

class Circle:
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14159 * self.radius * self.radius

# Example usage:
my_circle = Circle(5)
print("Area of the circle:", my_circle.area())


class Circle:
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14159 * self.radius * self.radius

# Example usage:
my_circle = Circle(5)
print("Area of the circle:", my_circle.area())


class BankAccount:
    def __init__(self, balance = 0):
        self.balance = balance
    def deposit(self, amount):
        self.balance += amount
    def withdraw(self, amount):
        self.balance -= amount 
            
account = BankAccount(1000000)
account.deposit(1000)
account.withdraw(160)

print(account.balance)

###Real-analogy
class Phone:
    def __init__(self,brand, storage, ram):
        self.brand = brand
        self.storage =storage
        self.ram = ram
    def call(self,number):
        print(f'Calling {number} from {self.brand}!' )


my_phone = Phone('Samsung', '128GB','16GB')
my_phone.call('123-456-789')
