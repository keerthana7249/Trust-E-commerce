def update_trust(seller, success):
    learning_rate = 0.05

    if success:
        seller.trust_score += learning_rate * (1 - seller.trust_score)
    else:
        seller.trust_score -= learning_rate * seller.trust_score

    seller.trust_score = max(0, min(1, seller.trust_score))