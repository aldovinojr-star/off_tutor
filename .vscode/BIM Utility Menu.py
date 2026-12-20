while True:

    user = input("Unit Converter, Filename Checker or Exit: ").lower()

    if user == "unit converter":
        value = input("Enter the length in mm: ")
        converted = float(value) / 1000
        print(f"{converted} m")       

    elif user == "filename checker":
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

    elif user == "exit":
        break

    else:
        print("invalid input")