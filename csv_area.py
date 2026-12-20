import csv

filename = input("Enter the CSV filename: ")

dimensions = {}

with open(filename, newline="") as file:
    reader = csv.reader(file)
    for row in reader:
        if len(row) >= 2:
            label = row[0].strip().lower()
            if label in ("length", "width"):
                dimensions[label] = float(row[1])

if "length" in dimensions and "width" in dimensions:
    length = dimensions["length"]
    width = dimensions["width"]
    area = length * width
    print(f"Length: {length}")
    print(f"Width: {width}")
    print(f"Area: {area}")
else:
    missing = [name for name in ("length", "width") if name not in dimensions]
    print(f"CSV is missing row(s) for: {', '.join(missing)}")