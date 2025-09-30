import streamlit as st

# --- Page setup ---
st.set_page_config(page_title="CryptoBuddy", page_icon="🌟", layout="wide")
st.title("💬 CryptoBuddy — Your AI-Powered Financial Sidekick")

DISCLAIMER = "⚠️ Crypto is risky — always do your own research (DYOR)."

# --- Sample crypto database ---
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

# --- Conversation history ---
if "messages" not in st.session_state:
    st.session_state.messages = []

# --- Display chat history ---
for msg in st.session_state.messages:
    if msg["role"] == "user":
        st.chat_message("user").write(msg["content"])
    else:
        st.chat_message("assistant").write(msg["content"])

# --- Rule-based chatbot logic (Lovable AI style) ---
def get_bot_reply(user_query):
    q = user_query.lower()

    if "sustainable" in q:
        recommend = max(crypto_db, key=lambda x: crypto_db[x]["sustainability_score"])
        return f"🌱 Yay! {recommend} is the most eco-friendly option. Mother Earth approves! 🌍\n{DISCLAIMER}"

    elif "trending" in q or "up" in q:
        trending = [c for c in crypto_db if crypto_db[c]["price_trend"] == "rising"]
        return f"📈 Hot picks right now: {', '.join(trending)}! These coins are on the move 🚀\n{DISCLAIMER}"

    elif "long-term" in q or "growth" in q:
        return "🚀 Cardano looks amazing for long-term growth. It’s like planting a money tree that also saves the planet 🌱😉\n" + DISCLAIMER

    elif "bitcoin" in q:
        return "💰 Bitcoin is the OG of crypto — massive market cap, strong trend, BUT very energy-hungry ⚡. Risky but legendary!\n" + DISCLAIMER

    elif "ethereum" in q:
        return "🧠 Ethereum is like the smart older cousin — powerful, widely used, and more eco-friendly than Bitcoin. Trend is stable but strong foundation 💪\n" + DISCLAIMER

    elif "cardano" in q:
        return "🌱 Cardano is the green hero of crypto! Low energy use, rising trend, and perfect if you care about sustainability 🌍✨\n" + DISCLAIMER

    elif "help" in q:
        return ("🤖 Here’s what I can help with:\n"
                "- Which crypto is trending up?\n"
                "- What’s the most sustainable coin?\n"
                "- Which crypto is good for long-term growth?\n"
                "- Tell me about Bitcoin / Ethereum / Cardano")

    else:
        return "😅 Oops! I’m not sure about that. But ask me about trends, sustainability, or growth — I love talking about those!"

# --- Chat input ---
if prompt := st.chat_input("Ask me about crypto trends, sustainability, or growth..."):
    # User message
    st.session_state.messages.append({"role": "user", "content": prompt})
    st.chat_message("user").write(prompt)

    # Bot reply
    reply = get_bot_reply(prompt)
    st.session_state.messages.append({"role": "assistant", "content": reply})
    st.chat_message("assistant").write(reply)
