
import csv

def calculate_area(length, width):
    return length * width

with open("rooms.csv", "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    valid_rooms = 0
    invalid_rooms = 0

    for room in reader:
        name = room["name"]

        try:
            length = float(room["length"])
            width = float(room["width"])

            area = calculate_area(length, width)
            print(f"{name}: {area} sqm")

            valid_rooms += 1

        except ValueError:
            print(f"{name}: Invalid room dimensions")

            invalid_rooms += 1

    print(valid_rooms)
    print(invalid_rooms)
