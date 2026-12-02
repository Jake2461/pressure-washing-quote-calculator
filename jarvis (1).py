
import os

def search_notes(question, folder="vault"):
  """Return the notes whose text contains a question word."""
  words = [w.strip("?.,!").lower() for w in question.split() if len(w) > 3]
  matches = []
  if not os.path.exists(folder):
    return matches
  for filename in os.listdir(folder):
    if not filename.endswith(".md"):
      continue
    with open(os.path.join(folder, filename)) as f:
      text = f.read()
      low = text.lower()
      hits = sum(1 for w in words if w in low)
      if hits > 0:
        matches.append((hits, filename, text))
  return matches

for hits, name, text in search_notes("What are my pressure washing prices?"):
  print(f"{hits} hits - {name}")

matches = search_notes("When is my practice job?")
matches.sort(reverse=True)  # most hits first

top_notes = "\n".join(text for hits, name, text in matches[:3])
print(f"Using {len(matches[:3])} notes out of {len(matches)} matches.")

import os
from openai import OpenAI
from google.colab import userdata

try:
    os.environ["OPENAI_API_KEY"] = userdata.get('OPENAI_API_KEY')
except Exception as e:
    print("Warning: Ensure you have set 'OPENAI_API_KEY' in the Colab Secrets panel.")

client = OpenAI()

def draft_email(to, subject, context_notes):
  prompt = (
      "Write a short, professional email draft."
      "Do NOT send it. Just return the draft text."
      f"To: {to}\nSubject: {subject}\n"
      f"Context from my notes:\n{context_notes}\n"
  )
  response = client.chat.completions.create(
      model="gpt-4o-mini",
      messages=[{"role": "user", "content": prompt}],
  )
  return response.choices[0].message.content

draft = draft_email(
    "cbrawner@nifi.org",
    "Thank you - Operations and Financial Manager application",
    top_notes,
)
print("DRAFT - NOT SENT:")
print(draft)
print()
print("Approve? Type yes to send (in real life, not in this code), no to discard.")

def draft_text(recipient, purpose, context_notes):
  prompt = (
      "Write a short text message draft, under 40 words."
      "Do NOT send it. Just return the draft text."
      f"To: {recipient}\nPurpose: {purpose}\n"
      f"Context:\n{context_notes}\n"
  )
  response = client.chat.completions.create(
      model="gpt-4o-mini",
      messages=[{"role": "user", "content": prompt}],
  )
  return response.choices[0].message.content

draft = draft_text(
    "Frank and Maria",
    "Confirm Friday Dec 4, 8 AM practice job at their driveway",
    top_notes,
)
print("DRAFT TEXT - NOT SENT:")
print (draft)

decision = input("Approve this draft? Type APPROVE or REJECT: ")
if decision.strip().upper() == "APPROVE":
  print ("Approved - you would send this yourself now. Code did NOT send it.")
else:
  print("Rejected - draft discarded, nothing sent.")
