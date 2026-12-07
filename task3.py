
import re
import csv

with open("task3.txt") as file:
    text = file.read()

ids = re.findall(r"(?<!\S)\d+(?!\S)", text)
names = re.findall(r"\b[A-Z][a-z]+\b", text)
emails = re.findall(r"[\w.-]+@[\w.-]+\.\w+", text)
dates = re.findall(r"\d{4}-\d{2}-\d{2}", text)
sites = re.findall(r"https?://\S+", text)

with open("result.csv", "w" , encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["ID", "Фамилия", "Email", "Дата", "Сайт"])
    writer.writerows(zip(ids, names, emails, dates, sites))
