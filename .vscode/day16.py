
doors = [
    {"id": "D-01", "fire_rating": "60 min"},
    {"id": "D-02", "fire_rating": ""},
    {"id": "D-03", "fire_rating": "90 min"}
]


def missing_firerating(doors):
    result = []


    for door in doors:
        if door["fire_rating"] == "":
            result.append(door["id"])

     
    return result
print(missing_firerating(doors))