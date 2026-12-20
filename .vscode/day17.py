
rooms = [
    {"name": "Office", "length": 5, "width": 4},
    {"name": "Meeting Room", "length": 8, "width": 6},
    {"name": "Storage", "length": 3, "width": 2}
]



def calculate_area(length, width):
    area = length * width
    return area 

for room in rooms:
    name = room["name"]
    area = calculate_area(room["length"], room["width"])
    print(f'{name}: {area} sqm')

3