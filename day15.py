filenames = [
    "PRJ01_Electrical.rvt",
    "PRJ01_Mechanical.rvt",
    "PRJ01_Plumbing.rvt",
    "PRJ02_Electrical.rvt",
    "PRJ01_FireProtection.pdf",
    "Electrical_PRJ01.rvt",
    "PRJ01Electrical.rvt",
    "PRJ01_Coordination.rvt.bak",
]

for filename in filenames:
    if filename.startswith("PRJ01_") and filename.endswith(".rvt"):
        result = "valid"
    else:
        result = "invalid"
    print(f"{filename}: {result}")