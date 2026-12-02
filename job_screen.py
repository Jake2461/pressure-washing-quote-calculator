%%writefile job_screen.py
# Week 4 - Job Screener for Jacob Robertson
# Model extracts facts from a posting, code decides PASS/FAIL.
# Filters: $75k+ base, no degree required, Grand Strand / remote,
# operations / general management, non-restaurant, sales last resort.
# API key lives in Colab Secrets as OPENAI_API_KEY - never in this file.

import json
from google.colab import userdata
from openai import OpenAI

client = OpenAI(api_key=userdata.get("OPENAI_API_KEY"))


def screen_job(pay, degree_required, location, is_restaurant, is_sales_heavy):
    """Return PASS/FAIL + reasons. pay is base salary as a number."""
    reasons = []

    if pay is None or pay < 75000:
        reasons.append(f"FAIL pay: ${pay} is below $75,000")
    if degree_required:
        reasons.append("FAIL degree: degree required")
    if location not in ["myrtle beach", "north myrtle beach", "grand strand", "remote"]:
        reasons.append(f"FAIL location: {location}")
    if is_restaurant:
        reasons.append("FAIL role: restaurant GM/AGM is a weak fit")
    if is_sales_heavy:
        reasons.append("FAIL role: sales-heavy, sales is last resort")

    if reasons:
        return "FAIL", reasons
    return "PASS", ["Passes all filters: $75k+, no degree required, location OK, ops role"]


tools = [
    {
        "type": "function",
        "function": {
            "name": "extract_job_facts",
            "description": "Extract the key facts from a job posting.",
            "parameters": {
                "type": "object",
                "properties": {
                    "pay": {"type": "number", "description": "Base salary as a number, or null if not stated."},
                    "degree_required": {"type": "boolean", "description": "True only if a degree is required, not just preferred."},
                    "location": {"type": "string", "description": "Location: remote, myrtle beach, north myrtle beach, grand strand, or the city named."},
                    "is_restaurant": {"type": "boolean"},
                    "is_sales_heavy": {"type": "boolean"},
                },
                "required": ["pay", "degree_required", "location", "is_restaurant", "is_sales_heavy"],
            },
        },
    }
]

posting = "Operations Manager, fully remote, $85,000-$100,000 base. Bachelor's preferred, not required. 5+ years operations experience."

response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[{"role": "user", "content": f"Extract the facts from this job posting: {posting}"}],
    tools=tools,
    tool_choice="auto",
)

message = response.choices[0].message
if message.tool_calls:
    args = json.loads(message.tool_calls[0].function.arguments)
    print("Extracted:", args)
    result, reasons = screen_job(args["pay"], args["degree_required"], args["location"], args["is_restaurant"], args["is_sales_heavy"])
    print(result)
    for r in reasons:
        print("-", r)
else:
    print("No tool call:", message.content)
