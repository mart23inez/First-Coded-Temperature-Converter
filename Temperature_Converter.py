# Third project being a temperature converter.

while True:
        while True:
            degrees_input = input("Enter your temperature's degrees: ").strip()
            try:
                degrees = float(degrees_input)
                break
            except ValueError:
                print(f"Error: '{degrees_input}' is not a valid number!")

        print("Temperature Units")
        print("1. Celsius")
        print("2. Fahrenheit")
        print("3. Kelvin")

        while True:
            user_temp_unit = input("Enter your temperature's unit (1, 2, or 3): ").strip()
            if user_temp_unit == "1":
                user_temp_unit = "Celsius"
                break
            elif user_temp_unit == "2":
                user_temp_unit = "Fahrenheit"
                break
            elif user_temp_unit == "3":
                user_temp_unit = "Kelvin"
                break
            else:
                print("Error: Not a valid input")
        

        redo = False

        while True:
            confirmation = input(f"Your temperature is {degrees} {user_temp_unit}, is that correct? (Y/N)").strip().upper()
            if confirmation == "N":
                    redo = True
                    print("Let's try again")
                    break
            elif confirmation == "Y":
                    redo = False
                    print("Great! Let's continue.")
                    break
            else:
                print("Error: Invalid input, please try again.")

        if redo:
            continue

        if user_temp_unit == "Celsius":
            print("1. Fahrenheit")
            print("2. Kelvin")
            while True:
                    new_temp = input("Enter your desired unit (1 or 2): ").strip()
                    if new_temp == "1":
                        fahrenheit = (degrees * 9/5) + 32
                        print(f"{degrees} {user_temp_unit} is equal to {fahrenheit} Fahrenheit")
                        break
                    elif new_temp == "2":
                        kelvin = degrees + 273.15
                        print(f"{degrees} {user_temp_unit} is equal to {kelvin} Kelvin")
                        break
                    else:
                        print("Error: Not a valid input.")
        elif user_temp_unit == "Fahrenheit":
            print("1. Celsius")
            print("2. Kelvin")
            while True:
                    new_temp = input("Enter your desired unit (1 or 2): ").strip()
                    if new_temp == "1":
                        celsius = (degrees - 32) * 5/9
                        print(f"{degrees} {user_temp_unit} is equal to {celsius} Celsius")
                        break
                    elif new_temp == "2":
                        kelvin = (degrees - 32) * 5/9 + 273.15
                        print(f"{degrees} {user_temp_unit} is equal to {kelvin} Kelvin")
                        break
                    else:
                        print("Error: Not a valid input.")
        elif user_temp_unit == "Kelvin":
            print("1. Celsius")
            print("2. Fahrenheit")
            while True:
                    new_temp = input("Enter your desired unit (1 or 2): ").strip()
                    if new_temp == "1":
                        celsius = degrees - 273.15
                        print(f"{degrees} {user_temp_unit} is equal to {celsius} Celsius")
                        break
                    elif new_temp == "2":
                        fahrenheit = (degrees - 273.15) * 9/5 + 32
                        print(f"{degrees} {user_temp_unit} is equal to {fahrenheit} Fahrenheit")
                        break
                    else:
                        print("Error: Not a valid input.")

        while True:
            restart_confirmation = input("Convert another temperature? (Y/N): ").strip().upper()
            if restart_confirmation == "Y":
                restart = True
                break
            elif restart_confirmation == "N":
                restart = False
                break
            else:
                print("Error: Invalid input, please try again.")

        if restart:
            continue
        else:
            break

# - Input validation using try/except so non-numeric temperatures don't crash it
# - Nested loops — smaller input loops inside one big loop that lets the user convert again
# - Flags to remember a loop's result and control the outer loop after breaking out
# - Re-prompting on invalid input at every prompt (degrees, unit, confirmation, restart)
# - All three conversion directions (C, F, K) with a confirmation and restart cycle
