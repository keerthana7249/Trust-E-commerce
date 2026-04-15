import random

class Seller:
    def __init__(self, name, price):
        self.name = name
        self.price = price
        self.trust_score = 0.5

    def negotiate(self, offer):
        min_price = self.price * (0.75 + random.uniform(0, 0.1))

        if offer >= min_price:
            return True
        return False