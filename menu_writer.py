import csv

menu = [
    ["Momo, Buff", 180, "Snacks"],
    ["Thakali Set", 450, "Meal"],
    ["Lassi", 120, "Drink"],
    ["Chowmein", 150, "Snacks"]
]
header = ["item", "price", "category"]

f = open("menu.csv", "w", newline="", encoding="utf-8")
writer = csv.writer(f)
writer.writerow(header)
writer.writerows(menu)
f.close()


f = open("menu.csv", "r", encoding="utf-8")
print(f.read())
f.close()   