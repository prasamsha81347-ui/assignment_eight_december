import csv

total = 0
top_item, top_price = "", 0


with open("menu.csv", "r", newline="", encoding="utf-8") as f:
    reader = csv.reader(f)
    
    header = next(reader)
    print("Header:", header)
    
    for row in reader:
        price = int(row[1])
        print(row, type(row[1]), price)
        

        total += price
        if price > top_price:
            top_price = price
            top_item = row[0]



print(f"Total: {total}")
print(f"Most expensive item: {top_item} ({top_price})")