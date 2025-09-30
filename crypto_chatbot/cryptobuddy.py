# ==============================
# CryptoBuddy - Rule-based Chatbot
# Your friendly crypto sidekick 🌟
# ==============================

crypto_db = {
    "Bitcoin": {
        "price_trend": "rising",
        "market_cap": "high",
        "energy_use": "high",
        "sustainability_score": 3
    },
    "Ethereum": {
        "price_trend": "stable",
        "market_cap": "high",
        "energy_use": "medium",
        "sustainability_score": 6
    },
    "Cardano": {
        "price_trend": "rising",
        "market_cap": "medium",
        "energy_use": "low",
        "sustainability_score": 8
    }
}

DISCLAIMER = "⚠️ Crypto is risky — always do your own research (DYOR)."

print("👋 Hey! I’m CryptoBuddy — your friendly crypto sidekick! 🌟")
print("Type 'help' for commands or 'exit' to quit.\n")

def summarize_coin(name, data):
    return (f"{name} — Trend: {data['price_trend']}, "
            f"Market cap: {data['market_cap']}, "
            f"Energy use: {data['energy_use']}, "
            f"Sustainability score: {data['sustainability_score']}/10")

while True:
    user_query = input("You: ")

    if user_query.lower() in ["exit", "quit"]:
        print("CryptoBuddy: Goodbye 👋 Stay safe and DYOR!")
        break

    elif "help" in user_query.lower():
        print("""
CryptoBuddy Commands:
 - Which crypto is trending up?
 - What’s the most sustainable coin?
 - Which crypto should I buy for long-term growth?
 - Tell me about Bitcoin / Ethereum / Cardano
 - Compare Bitcoin vs Ethereum
 - exit (quit the chatbot)
        """)

    elif "sustainable" in user_query.lower():
        recommend = max(crypto_db, key=lambda x: crypto_db[x]["sustainability_score"])
        print(f"CryptoBuddy: 🌱 {recommend} is the most sustainable coin!")
        print(summarize_coin(recommend, crypto_db[recommend]))
        print(DISCLAIMER)

    elif "trending" in user_query.lower():
        trending = [c for c in crypto_db if crypto_db[c]["price_trend"] == "rising"]
        print(f"CryptoBuddy: 📈 {', '.join(trending)} are trending up!")
        for c in trending:
            print(summarize_coin(c, crypto_db[c]))
        print(DISCLAIMER)

    elif "long-term" in user_query.lower() or "growth" in user_query.lower():
        sustainable = max(crypto_db, key=lambda x: crypto_db[x]["sustainability_score"])
        profitable = None
        for c, data in crypto_db.items():
            if data["price_trend"] == "rising" and data["market_cap"] == "high":
                profitable = c
                break

        print("CryptoBuddy: For long-term growth, here’s what I suggest 🚀:")
        print(f" - {sustainable} 🌱 (best sustainability score)")
        if profitable:
            print(f" - {profitable} 📈 (rising trend with strong market cap)")
        print(DISCLAIMER)

    elif "tell me about" in user_query.lower():
        coin_name = user_query.lower().replace("tell me about", "").strip().capitalize()
        if coin_name in crypto_db:
            print(f"CryptoBuddy: Here’s some info on {coin_name}:")
            print(summarize_coin(coin_name, crypto_db[coin_name]))
            print(DISCLAIMER)
        else:
            print("CryptoBuddy: Sorry, I don’t know that coin yet.")

    elif "compare" in user_query.lower():
        parts = user_query.lower().replace("compare", "").replace("vs", "").split()
        if len(parts) >= 2:
            coin1, coin2 = parts[0].capitalize(), parts[1].capitalize()
            if coin1 in crypto_db and coin2 in crypto_db:
                print(f"CryptoBuddy: Comparing {coin1} vs {coin2}:")
                print(f" - {coin1}: {summarize_coin(coin1, crypto_db[coin1])}")
                print(f" - {coin2}: {summarize_coin(coin2, crypto_db[coin2])}")
                print(DISCLAIMER)
            else:
                print("CryptoBuddy: One of those coins is not in my database.")
        else:
            print("CryptoBuddy: Try 'Compare Bitcoin vs Ethereum'.")

    else:
        print("CryptoBuddy: Hmm 🤔 I can answer about sustainability, trending, long-term growth, coin info, or comparisons. Type 'help' for examples.")
