import csv

def calculate_area(length, width):
    return length * width

with open("rooms.csv", "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)


    
    for room in reader:
        name = room["name"]
        

        # Add try and except here
        try:
            length = float(room["length"])
            width = float(room["width"])

            area = calculate_area(length, width)

            print(f"{name}: {area} sqm")

        except ValueError:
            print(f"{name}: Invalid room dimensions")