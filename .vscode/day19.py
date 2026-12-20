rooms = [
    {"name": "Office", "length": 5, "width": 4},
    {"name": "Meeting Room", "length": 8, "width": 6},
    {"name": "Storage", "length": 3, "width": 2}
]       


def calculate_area(length, width):
    return length * width


def find_large_rooms(rooms, limit):
    large_rooms = []

    for room in rooms:
        name = room["name"]
        area = calculate_area(room["length"], room["width"])

        if area > limit:
            large_rooms.append(name)


    return large_rooms


result = find_large_rooms(rooms, 25)
print(result)  X
