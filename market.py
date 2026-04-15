from agents.buyer import Buyer
from agents.seller import Seller
from models.trust_model import update_trust
from models.negotiation import negotiate_price

def run_simulation():
    buyer = Buyer("Alice", 1000)

    sellers = [
        Seller("Seller1", 900),
        Seller("Seller2", 850),
        Seller("Seller3", 950)
    ]

    results = []

    for i in range(10):
        chosen = buyer.choose_seller(sellers)

        success, offer = negotiate_price(buyer, chosen)

        update_trust(chosen, success)

        results.append({
            "round": i + 1,
            "seller": chosen.name,
            "offer": round(offer, 2),
            "success": success,
            "trust": round(chosen.trust_score, 2)
        })

    return results