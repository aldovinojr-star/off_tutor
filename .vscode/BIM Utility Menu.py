while True:

    user = input("Unit Converter, Filename Checker or Exit: ").lower()

    if user == "unit converter":
        value = input("Enter the length in mm: ")
        converted = float(value) / 1000
        print(f"{converted} m")       

    elif user == "filename checker":
        print("filename checker selected")

    elif user == "exit":
        break

    else:
        print("invalid input")