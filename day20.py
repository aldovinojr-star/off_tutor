import csv

with open("rooms.csv", "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for room in reader:
        print(room)