
from google.colab import drive
from google.colab import userdata
from openai import OpenAI

drive.mount('/content/drive')

client = OpenAI(api_key=userdata.get("OPENAI_API_KEY"))

note_files = [
    "/content/drive/MyDrive/Home.md",
    "/content/drive/MyDrive/Business = Robertson's Pressure Washing.md",
    "/content/drive/MyDrive/Career - Job Search.md",
    "/content/drive/MyDrive/Finance - Debt Payoff.md",
]

notes = ""
for name in note_files:
  try:
    with open(name) as f:
      notes += f"\n--- {name} --- \n" + f.read()
  except FileNotFoundError:
    print(f"Missing: {name} - upload it to Colab Files first.")

print(f"Loaded {len(notes)} characters of notes.")
print(notes[:500])

def ask_from_notes(question):
  prompt = (
      "Use ONLY these notes to answer."
      "If the answer is not in the notes, say 'I don't know.' "
      f"Notes: \n{notes}\n"
      f"Question: {question}"
  )
  response = client.chat.completions.create(
      model="gpt-4o-mini",
      messages=[{"role": "user", "content": prompt}],
  )
  return response.choices[0].message.content

print(ask_from_notes("What are my pressure washing prices?"))
print(ask_from_notes("What is my favorite colour?"))

briefing_prompt = (
    "Use ONLY these notes to write a short morning briefing."
    "Format: Top 3 today (one line each), then one line for Decisions needed."
    "If a fact is not in the notes, do not invent it - leave it out."
    f"Notes:\n{notes}"
)

response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[{"role": "user", "content": briefing_prompt}],
)
print(response.choices[0].message.content)

from datetime import date

today_facts = f"""
Today is {date.today()}.
Work: 8:00-5:30, Oceanfront Helicopters.printBills due soon: Quicksilver $80 Dec.4, car $236.06 Dec 12, Discover $35 Dec 14.
Pracitce job: Fri Dec 4, 8 AM, Frank and Maria's driveway.
Citi extra payment: $200 paid Dec 2, balance -$1,100.96.
"""

briefing_prompt = (
    "Use ONLY these notes to write a short morning briefing."
    "Format: Top 3 today (one line each), then one line for Decisions needed."
    "Do not invent anything."
    f"Notes:\n{notes}\n"
    f"Today's facts:\n{today_facts}"
)
