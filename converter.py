# COMMAND-LINE UNIT CONVERTER

# Length Conversion
def km_to_miles(km):
    return km * 0.621371

def miles_to_km(miles):
    return miles / 0.621371


# Weight Conversion
def kg_to_pounds(kg):
    return kg * 2.20462

def pounds_to_kg(pounds):
    return pounds / 2.20462


# Temperature Conversion
def celsius_to_fahrenheit(c):
    return (c * 9/5) + 32

def fahrenheit_to_celsius(f):
    return (f - 32) * 5/9


# Get Valid Number
def get_number():
    while True:
        value = input("Enter value: ").strip()

        if not value:
            print("Input cannot be empty!")
            continue

        try:
            number = float(value)

            if number != number or abs(number) == float("inf"):
                print("Please enter a finite number!")
                continue

            return number

        except ValueError:
            print("Invalid input! Enter numbers only.")


# Main Program
while True:

    print("\n===== UNIT CONVERTER =====")
    print("1. Kilometers to Miles")
    print("2. Miles to Kilometers")
    print("3. Kilograms to Pounds")
    print("4. Pounds to Kilograms")
    print("5. Celsius to Fahrenheit")
    print("6. Fahrenheit to Celsius")
    print("7. Exit")

    choice = input("Enter your choice: ").strip()

    if choice == "7":
        print("Thank you for using Unit Converter!")
        break

    if choice not in ["1", "2", "3", "4", "5", "6"]:
        print("Invalid menu option! Try again.")
        continue

    number = get_number()

    if choice in ["1", "2", "3", "4"] and number < 0:
        print("Length and weight cannot be negative!")
        continue

    if choice == "1":
        print(f"Result: {km_to_miles(number):.2f} miles")

    elif choice == "2":
        print(f"Result: {miles_to_km(number):.2f} km")

    elif choice == "3":
        print(f"Result: {kg_to_pounds(number):.2f} pounds")

    elif choice == "4":
        print(f"Result: {pounds_to_kg(number):.2f} kg")

    elif choice == "5":
        print(f"Result: {celsius_to_fahrenheit(number):.2f} Fahrenheit")

    elif choice == "6":
        print(f"Result: {fahrenheit_to_celsius(number):.2f} Celsius")