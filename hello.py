class product:
    def __init__(self,name,price):
        self.name = name 
        self.price = price
    def get_price(self):
        return self.__price , self.name
    def __str__(self):
        return f"the name of the product is {self.name} and the price is {self.price}"
class DP(product):
    def __init__(self,name,price,discount):
        super().__init__(name,price)
        self.discount = discount
    def __str__(self):
        total = self.price - self.discount
        return f"the name of the product is {self.name} and the price is {total}"
p1 = product("laptoP",1000)
p2 = DP("phone",500,100)
print(p1)
print(p2)