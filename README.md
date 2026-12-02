# Pressure Washing Quote Calculator

A Python program for Robertson's Pressure Washing LLC.
Enter a driveway size and get the approved price instantly.

## Prices

- 1-car driveway: $125
- Standard 2-car driveway: $175
- 3-car / oversized driveway: $250
- Minimum per visit: $100

## How to run

1. Install Python 3.
2. Run: python quote_calculator.py
3. Type a size when asked: 1-car, 2-car, 3-car, or oversized.

## What I learned building this

Variables, lists, dictionaries, functions, conditionals,
loops, and reading and writing files in Python.

## Week 2 — Quote Agent

`quote_agent.py` sends a customer question to a real AI model,
but the price always comes from `get_quote()` in Python —
the model writes the sentence, the code supplies the price.

## Week 3 — Function Calling + Saved Quotes

`quote_agent.py` now lets the model pick the service/size from the
customer's own words (function calling), prices still always come from
code, every quote is saved to `quotes.txt`, and it quotes sidewalk
and patio as well as driveways.

## Week 4 — Job Screener + Chat Loop

`job_screen.py` extracts pay, degree, location, and role from a job
posting and scores it against my $75k+ / no-degree-required filters —
code decides PASS/FAIL, never the model. `quote_agent.py` now runs
as a chat loop until the customer types quit, saving each quote.

## Week 5 - Jarvis Memory + Daily Briefing

'jarvis.py' loads my Obsidian vault notes as long-term memory, adds
today's facts in code as short-term memory, and writes a morning
briefing from them. If an answer is not in the notes, it says
"I don't know" instead of guessing

# Week 6 - Jarvis Search + Draft Actions
`jarvis.py` now searches my notes by keyword and only loads the
top matches, instead of loading everything. It can draft an email
or text from those notes — but it never sends anything. I approve
every draft before it goes out.
