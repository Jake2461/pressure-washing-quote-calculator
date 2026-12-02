# Week 3 - Quote Agent v3 for Robertson's Pressure Washing LLC
# Model picks the service/size from the customer's words (function calling).
# Prices always come from code, never from the model.
# Every quote is saved to quotes.txt.
# API key lives in Colab Secrets as OPENAI_API_KEY - never in this file.

import json
from datetime import date
from google.colab import userdata
from openai import OpenAI

client = OpenAI(api_key=userdata.get("OPENAI_API_KEY"))

SERVICES = {
    "driveway 1-car": 125,
    "driveway 2-car": 175,
    "driveway 3-car": 250,
    "driveway oversized": 250,
    "sidewalk": 75,
    "patio": 125,
}

def get_service_quote(service):
    """Return the price for a service, or None if not recognised."""
    key = service.strip().lower()
    return SERVICES.get(key)


tools = [
    {
        "type": "function",
        "function": {
            "name": "get_service_quote",
            "description": "Get the approved price for a pressure washing service.",
            "parameters": {
                "type": "object",
                "properties": {
                    "service": {
                        "type": "string",
                        "description": "The service: 'driveway 1-car', 'driveway 2-car', 'driveway 3-car', 'driveway oversized', 'sidewalk', or 'patio'.",
                    }
                },
                "required": ["service"],
            },
        },
    }
]

customer_question = "How much to clean my 3-car driveway?"

messages = [{"role": "user", "content": customer_question}]

response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=messages,
    tools=tools,
    tool_choice="auto",
)

message = response.choices[0].message
messages.append(message)

if message.tool_calls:
    call = message.tool_calls[0]
    args = json.loads(call.function.arguments)
    service = args["service"]
    price = get_service_quote(service)

    if price is None:
        print("Sorry, I don't recognise that service.")
    else:
        messages.append({
            "role": "tool",
            "tool_call_id": call.id,
            "content": json.dumps({"price": price}),
        })

        final = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=messages,
        )
        print(final.choices[0].message.content)
        print()
        print(f"[Price came from code, not the model: ${price}]")

        # Save the quote to quotes.txt
        with open("quotes.txt", "a") as f:
            f.write(f"{date.today()} | {customer_question} | service={service} | price=${price}\n")
        print("Saved to quotes.txt")
else:
    print(message.content)
