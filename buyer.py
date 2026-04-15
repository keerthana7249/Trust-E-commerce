class Buyer:
    def __init__(self, name, budget):
        self.name = name
        self.budget = budget

    def choose_seller(self, sellers):
        best_seller = None
        best_score = -1

        for seller in sellers:
            score = (0.7 * seller.trust_score) + (0.3 * (1 / seller.price))
            if score > best_score:
                best_score = score
                best_seller = seller

        return best_seller