from flask import Flask, render_template
import random

app = Flask(__name__)

# -------- SELLER AGENT -------- #
class SellerAgent:
    def __init__(self, name):
        self.name = name
        self.trust = round(random.uniform(0.4, 0.7), 2)
        self.reputation = round(random.uniform(0.4, 0.7), 2)
        self.base_price = random.randint(700, 1000)

    def make_offer(self):
        fluctuation = random.randint(-100, 100)
        return self.base_price + fluctuation

    def update(self, success):
        if success:
            self.trust = min(1.0, round(self.trust + random.uniform(0.01, 0.05), 2))
            self.reputation = min(1.0, round(self.reputation + random.uniform(0.01, 0.05), 2))
        else:
            self.trust = max(0.0, round(self.trust - random.uniform(0.02, 0.06), 2))
            self.reputation = max(0.0, round(self.reputation - random.uniform(0.02, 0.06), 2))


# -------- BUYER AGENT -------- #
class BuyerAgent:
    def __init__(self):
        self.max_price = random.randint(750, 900)

    def evaluate(self, seller, offer):
        score = (seller.trust + seller.reputation) / 2

        # Add randomness for realism
        randomness = random.uniform(-0.1, 0.1)
        score += randomness

        if offer <= self.max_price and score > 0.5:
            return "accept"
        elif offer > self.max_price:
            return "negotiate"
        else:
            return "reject"

    def counter_offer(self, offer):
        return offer - random.randint(50, 120)


# -------- SIMULATION -------- #
def run_simulation():
    buyer = BuyerAgent()

    sellers = [
        SellerAgent("Seller1"),
        SellerAgent("Seller2"),
        SellerAgent("Seller3")
    ]

    results = []

    for r in range(1, 11):
        round_data = []

        for seller in sellers:
            offer = seller.make_offer()
            decision = buyer.evaluate(seller, offer)

            final_price = offer
            status = ""
            buyer_action = ""

            if decision == "accept":
                status = "Accepted"
                buyer_action = "Buyer accepted directly"
                seller.update(True)

            elif decision == "negotiate":
                counter = buyer.counter_offer(offer)

                if counter >= seller.base_price - 120:
                    final_price = counter
                    status = "Negotiated & Accepted"
                    buyer_action = f"Buyer negotiated to ₹{counter}"
                    seller.update(True)
                else:
                    status = "Rejected"
                    buyer_action = "Negotiation failed"
                    seller.update(False)

            else:
                status = "Rejected"
                buyer_action = "Buyer rejected offer"
                seller.update(False)

            round_data.append({
                "seller": seller.name,
                "offer": offer,
                "final_price": final_price,
                "status": status,
                "buyer_action": buyer_action,
                "trust": seller.trust,
                "reputation": seller.reputation
            })

        results.append({
            "round": r,
            "data": round_data
        })

    return results


# -------- ROUTE -------- #
@app.route('/')
def index():
    simulation = run_simulation()
    return render_template('index.html', simulation=simulation)


if __name__ == '__main__':
    app.run(debug=True)