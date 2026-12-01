# Week 2 - Quote Agent for Robertson's Pressure Washing LLC
# The model writes the sentence, get_quote() supplies the price.
# API key lives in Colab Secrets as OPENAI_API_KEY - never in this file.

from google.colab import userdata
from openai import OpenAI

client = OpenAI(api_key=userdata.get("OPENAI_API_KEY"))

PRICES = {
    "1-car": 125,
    "2-car": 175,
    "3-car": 250,
    "oversized": 250,
}

def get_quote(driveway_size):
    """Return the price for a driveway size, or None if not recognised."""
    size = driveway_size.strip().lower()
    return PRICES.get(size)


customer_question = "How much is a standard 2-car driveway?"
size = "2-car"

# Step 1 - CODE decides the price, not the model.
price = get_quote(size)

# Step 2 - Unknown size? Stop here, don't send a prompt.
if price is None:
    print("Sorry, I don't recognise that size.")
else:
    # Step 3 - Build a prompt WITH the real price already in it.
    prompt = (
        "You are a helpful assistant for Robertson's Pressure Washing LLC. "
        f"The approved price for a {size} driveway is ${price}. "
        "Answer this customer question in one friendly sentence, using that exact price. "
        f"Customer question: {customer_question}"
    )

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
    )

    print(response.choices[0].message.content)
    print()
    print(f"[Price came from get_quote(), not the model: ${price}]")
