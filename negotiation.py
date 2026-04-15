def negotiate_price(buyer, seller):
    offer = buyer.budget * 0.8

    for i in range(3):
        if seller.negotiate(offer):
            return True, offer

        offer += buyer.budget * 0.05

    return False, offer