#### Beginner — Search for Patterns

import re

text = "My student ID is s12345 and my room is B204"

# TODO 1: Use re.search to find a single digit anywhere in the text
# search for a single digit in the text \d matches any number digit
match = re.search(r"\d", text)  
if match:
    print(f"First digit: {match.group()}")
    print(f"Found at position: {match.start()}")

# TODO 2: Search for an uppercase letter followed by a digit (like B2)
# [A-Z] matches any uppercase letter, \d matches any digit, together they match a letter followed by a digit
match2 = re.search(r"[A-Z]\d", text)  
if match2:
    print(f"Letter-digit pair: {match2.group()}")
    print(f"Span: {match2.span()}")

# TODO 3: Search for "s" followed by exactly 5 digits (the student ID)
# search for s specifically followed by exactly 5 digits on the dot which basically only fits the student ID 
match3 = re.search(r"s\d{5}", text)
if match3:
    print(f"Student ID: {match3.group()}")



import re

text = "My phone is 555-1234 and my zip is 46802"

# TODO 1: Find the first sequence of one or more digits
# look for a string of digits thats atleast one digit long
# captures all the sequences so 555 1234 and 46802 but were just looking for the first one
match = re.search(r"\d+", text) 
if match:
    print(f"First number: {match.group()}")

# TODO 2: Find the first sequence of one or more word characters
# \w+ matches one or more word characters (letters, digits, or underscores)
# should just catch the first my and move it on through
match2 = re.search(r"\w+", text)  
if match2:
    print(f"First word: {match2.group()}")

# TODO 3: Search for optional "s" — match "cat" or "cats"
for word in ["cat", "cats", "catch"]:
    m = re.search(r"^cats?$", word)
    found = m.group() if m else "no match"
    print(f"'{word}' → {found}")

def total_by_category(purchases):
    totals = {}
    for category, amount in purchases:     # unpack each (category, amount) tuple
        totals[category] = totals.get(category, 0) + amount
    return totals


def word_count(text):
    counts = {}
    for word in text.split():          # split() with no argument splits on any whitespace
        word = word.lower()            # case-insensitive counting
        counts[word] = counts.get(word, 0) + 1
    return counts

