
rooms = [
    {"name": "Office", "length": 5, "width": 4},
    {"name": "Meeting Room", "length": 8, "width": 6},
    {"name": "Storage", "length": 3, "width": 2}
]

def calculate_area(length, width):
    area = length * width
    return area

large_rooms = []

for room in rooms:
    name = room["name"]
    area = calculate_area(room["length"], room["width"])
    
    if area > 25:

        large_rooms.append(name)

    print(f"{name}: {area} sqm")


print(large_rooms)


