doors = [
    {"mark": "D-01", "fire_rating": "60 min"},
    {"mark": "D-02", "fire_rating": ""},
    {"mark": "D-03", "fire_rating": "30 min"},
]

for door in doors:
   if door["fire_rating"] == "":
      print(f"missing fire rating {door['mark']}")