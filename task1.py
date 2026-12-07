import re

with open("task1-en.txt") as file:
    text = file.read()

res = re.findall(r"\bFig\.\s+\d+\b", text)
print(res)

res = re.findall(r"\b[a-zA-Z]{4}\b", text)
print(res)