elements= ["Door", "Wall", "Door"]
count = {}

for element in elements:
    if element in count:
        count[element] += 1

    else:
        count[element] = 1

print(count)