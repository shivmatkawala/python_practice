# Regular Expressions:
    # A Regular Expression is a pattern that describes text.
    # Use it search, validate, extract or replace.


import re

# text = 'My phone is 98765-43210, Your pnone is 78903-12345'
# match = re.search(r"\d{5}-\d{5}", text)
# print(match.group())

# Always use raw string r"...."

# print("\n")
# print(r"\n")

# Literals and Core Functions:

# text = "I love Python. Python is fun."
# print(re.search(r"Python", text))
# print(re.search(r"Java", text))


# Three Matching Functions, and differences:

# print(re.search(r"cat", "the cat sat"))  # Finds anywhere  --> match
# print(re.match(r"cat", "the cat sat"))   # must match at start --> None
# print(re.fullmatch(r"cat", "cat"))       # entire string must match  --> match
# print(re.fullmatch(r"cat", 'cats'))      # None


# m = re.search(r"cat", "the cat sat")
# print(m.group())     # 'cat'   matched text
# print(m.start())
# print(m.end())
# print(m.span())


# if m := re.search(r"dog", "the cat sat"):
#     print(m.group())
# else:
#     print("No match")


#-----------------------------
# The . matches any single charecter except newline
# print(re.findall(r"c.t", "cat cot cut c\nt c t"))


# Escaping Special Charecters
# . ^ $ * ? {} [] \ | () have special meaning.
# Escape them with \ to match literally

# print(re.search(r"3\.14", "pi is 3.14"))
# print(re.escape("a.b*c"))


# Charecter clasees and Anchors:
# Square Brackets match one charecter from a set

# print(re.findall(r"[aeiou]", "education"))
# print(re.findall(r"[a-z]", "Hello World"))
# print(re.findall(r"[A-Za-z]", "Hi 42!"))
# print(re.findall(r"[^0-9]", "ab12"))
# print(re.findall(r"[^A-Za-z0-9]", "This is Me 1234 $"))


# Shorthand CLasses:
# \d  digit [0-9]
# \D  no-digit  [^0-9]
# \w  word char (letters, digits, _)  [A-Za-z0-9_]
# \W  non-word char [^A-Za-z0-9_]
# \s  whitespace, Space, Tab, Newline   
# \S  no-whitespace

# print(re.findall(r"\d", "Room 404, floor 4"))
# print(re.findall(r"\w+", "hi, there!"))
# print(re.split(r"\s", "a b\tc\nd"))


# Anchors match position, not charecters
#  ^     start of string
#  $     end of string
#  \b    word boundary
#  \B    not a word boundary
# 
# print(re.search(r"^Hello", "Hello World"))
# print(re.search(r"^World", "Hello World"))
# print(re.search(r"World$", "Hello World"))

# print(re.findall(r"\bcat\b", "cat concatenate cat"))
# print(re.findall(r"cat", "cat concatenate cat"))


# Quantifiers
# Quantifiers say how may times the previous item repeats

# *          0 or more
# +          1 or more
# ?          0 or 1
# {n, m}     between n and m
# {n}        exactly n
# {n,}       n or more


# print(re.findall(r"colou?r", "color colour"))
# print(re.findall(r"\d+", "a12 b345 c6"))
# print(re.findall(r"\d{3}", "12 123 1234 12345"))
# print(re.findall(r"\d{2,4}", "1 12 123 1234 12345"))


# Greedy vs Lazy: By default Quantifiers are greedy(match as much as possible)
# Add ? to make them lazy (match ast little as possible)

# html = "<b>bold</b> and <i>italic</i>"
# print(re.findall(r"<.+>", html))   # greedy
# print(re.findall(r"<.+?>", html))  # Lazy


# Groups, Alterations, Backreferences

# Alteration | means "or"

# print(re.findall(r"cat|dog", "cat and dog and bird"))

# Capturing groups ()  extract part of a match

# m = re.search(r"(\d{2})/(\d{2})/(\d{4})", "Date: 13/12/2005")
# print(m.group(0))
# print(m.group(1))
# print(m.group(2))
# print(m.group(3))
# print(m.groups())


# text = "Order 101 shipped. Order 202 pending. Order 303 shipped"

# print(re.findall(r"\d+", text))
# print(re.findall(r"Order (\d+) (\w+)", text))

# for m in re.finditer(r"\d+", text):
#     print(m.group(), m.span())
