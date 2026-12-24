import csv

def calculate_area(length, width):
    return length * width

with open("rooms.csv", "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    total_area = 0
    result = []

    for room in reader:
        name = room["name"]
        length = float(room["length"])
        width = float(room["width"])

        area = calculate_area(length, width)
        total_area += area

        print(f"{name}: {area}")
        result.append([name, area])

    print(f"Total Building Area: {total_area} sqm")

with open("room_areas.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)

    writer.writerow(["name", "area"])

    for row in result:
        writer.writerow(row)