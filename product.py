class Product:
    def __init__(self, name, brand, price):
        self.name = name
        self.group = "Product"
        self.brand = brand
        self.price = price

    def __repr__(self):
        return f"{self.__dict__}"

class Electronic(Product):
    def __init__(self, name, brand, price,voltage):
        super().__init__(name,brand, price)
        self.group += "/Electronic"
        self.voltage = voltage

class Laptop(Electronic):
    def __init__(self, name, brand, price,voltage, ram, cpu):
        super().__init__(name, brand, price,voltage)
        self.group += "/Laptop"
        self.ram = ram
        self.cpu = cpu

class Aser(Laptop):
    def __init__(self, name, brand, price, voltage, ram, cpu):
        super().__init__(name , brand, price, voltage, ram, cpu)
        self.group += "/Asur"

class Asus(Laptop):
    def __init__(self, name, brand, price, voltage, ram, cpu):
        super().__init__(name, brand, price, voltage, ram, cpu)
        self.group += "/Asus"

class Mobile(Electronic):
    def __init__(self,name, brand, price,voltage, page_size):
        super().__init__(name, brand, price,voltage)
        self.group += "/Mobile"
        self.page_size = page_size

class Samsung(Mobile):
    def __init__(self,name, brand, price,voltage, page_size):
        super().__init__(name, brand, price,voltage, page_size)
        self.group += "/Samsung"

class Iphone(Mobile):
    def __init__(self, name, brand, price, voltage, page_size):
        super().__init__(name, brand, price, voltage, page_size)
        self.group += "/Iphone"

class Cloth(Product):
    def __init__(self,name, brand, price, size):
        super().__init__(name, brand, price)
        self.group += "/Cloth"
        self.size = size

class Food(Product):
    def __init__(self,name, brand, price, production_date, expiration_date):
        super().__init__(name, brand, price)
        self.group += "/Food"
        self.production_date = production_date
        self.expiration_date = expiration_date

class Water(Food):
    def __init__(self,name, brand, price, production_date, expiration_date):
        super().__init__(name, brand, price, production_date, expiration_date)
        self.group += "/Water"

class IceCream(Food):
    def __init__(self, name, brand, price, production_date, expiration_date):
        super().__init__(name, brand, price, production_date, expiration_date)
        self.group += "/IceCream"


class Health(Product):
    def __init__(self,name, brand, price, production_date, expiration_date, consumer_type):
        super().__init__(name, brand, price)
        self.group += "/Health"
        self.production_date = production_date
        self.expiration_date = expiration_date
        self.consumer_type = consumer_type

class Shampoo(Health):
    def __init__(self,name, brand, price, production_date, expiration_date, consumer_type):
        super().__init__(name, brand, price, production_date, expiration_date, consumer_type)
        self.group += "/Shampoo"

class Cream(Health):
    def __init__(self, name, brand, price, production_date, expiration_date, consumer_type):
        super().__init__(name, brand, price, production_date, expiration_date, consumer_type)
        self.group += "/Cream"

laptop=Asus("aa","bbbb","12000","13","dddd","ffff")
print(laptop)