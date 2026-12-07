import re

with open("task2.html") as file:
    text = file.read()

res = re.findall(r"font-style:\s*[^;]+", text)
print(res)

res = re.findall(r"font-size:\s*[^;]+", text)
print(res)
