class Ticket:
    def __init__(self, name, base_price):
        self.name = name
        self.base_price = base_price

    def get__name(self):
        return self.name    

    def price(self):
        return self.base_price


concert = Ticket("Concert", 200)
museum = Ticket("Museum", 150)
print(concert.get__name(), concert.price())
print(museum.get__name(), museum.price())
