# ============================================================
# PROJECT 01: INTERACTIVE CALCULATOR & UNIT CONVERTER
# Internship Project
# Language: Python
# ============================================================


# -------------------- INPUT VALIDATION --------------------

def get_number(message):
    """
    Get a valid numeric input from the user.
    """
    while True:
        try:
            number = float(input(message))
            return number

        except ValueError:
            print("Invalid input! Please enter a valid number.")


def get_choice(message, valid_choices):
    """
    Get a valid menu choice from the user.
    """
    while True:
        choice = input(message).strip()

        if choice in valid_choices:
            return choice

        print("Invalid choice! Please select a valid option.")


# -------------------- BASIC CALCULATOR --------------------

def basic_calculator():

    print("\n========== BASIC CALCULATOR ==========")

    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")

    choice = get_choice(
        "Enter your choice: ",
        ["1", "2", "3", "4"]
    )

    num1 = get_number("Enter the first number: ")
    num2 = get_number("Enter the second number: ")

    if choice == "1":

        result = num1 + num2
        operator = "+"

    elif choice == "2":

        result = num1 - num2
        operator = "-"

    elif choice == "3":

        result = num1 * num2
        operator = "*"

    elif choice == "4":

        if num2 == 0:
            print("Error! Division by zero is not allowed.")
            return

        result = num1 / num2
        operator = "/"

    print("\n---------- RESULT ----------")

    print(f"{num1} {operator} {num2} = {result}")


# -------------------- CURRENCY CONVERTER --------------------

def currency_converter():

    print("\n========== CURRENCY CONVERTER ==========")

    print("Convert one currency into another.")

    amount = get_number("Enter the amount: ")

    if amount < 0:
        print("Amount cannot be negative.")
        return

    from_currency = input(
        "Enter the source currency (e.g., INR): "
    ).strip().upper()

    to_currency = input(
        "Enter the target currency (e.g., USD): "
    ).strip().upper()

    if not from_currency or not to_currency:
        print("Currency names cannot be empty.")
        return

    if from_currency == to_currency:
        print(f"{amount:.2f} {from_currency} = "
              f"{amount:.2f} {to_currency}")
        return

    exchange_rate = get_number(
        f"Enter the exchange rate (1 {from_currency} = "
        f"how many {to_currency}): "
    )

    if exchange_rate <= 0:
        print("Exchange rate must be greater than zero.")
        return

    converted_amount = amount * exchange_rate

    print("\n---------- RESULT ----------")

    print(
        f"{amount:.2f} {from_currency} = "
        f"{converted_amount:.2f} {to_currency}"
    )


# -------------------- UNIT CONVERTER --------------------

def unit_converter():

    print("\n========== UNIT CONVERTER ==========")

    print("1. Kilometers to Miles")
    print("2. Miles to Kilometers")
    print("3. Celsius to Fahrenheit")
    print("4. Fahrenheit to Celsius")

    choice = get_choice(
        "Enter your choice: ",
        ["1", "2", "3", "4"]
    )

    # Kilometers to Miles
    if choice == "1":

        kilometers = get_number("Enter distance in kilometers: ")

        miles = kilometers * 0.621371

        print(
            f"{kilometers} kilometers = "
            f"{miles:.2f} miles"
        )

    # Miles to Kilometers
    elif choice == "2":

        miles = get_number("Enter distance in miles: ")

        kilometers = miles / 0.621371

        print(
            f"{miles} miles = "
            f"{kilometers:.2f} kilometers"
        )

    # Celsius to Fahrenheit
    elif choice == "3":

        celsius = get_number("Enter temperature in Celsius: ")

        fahrenheit = (celsius * 9 / 5) + 32

        print(
            f"{celsius} Celsius = "
            f"{fahrenheit:.2f} Fahrenheit"
        )

    # Fahrenheit to Celsius
    elif choice == "4":

        fahrenheit = get_number(
            "Enter temperature in Fahrenheit: "
        )

        celsius = (fahrenheit - 32) * 5 / 9

        print(
            f"{fahrenheit} Fahrenheit = "
            f"{celsius:.2f} Celsius"
        )


# -------------------- MAIN MENU --------------------

def main():

    print("\n========================================")
    print("     INTERACTIVE CALCULATOR")
    print("          & UNIT CONVERTER")
    print("========================================")

    while True:

        print("\n--------------- MAIN MENU ---------------")

        print("1. Basic Calculator")
        print("2. Currency Converter")
        print("3. Unit Converter")
        print("4. Exit")

        choice = get_choice(
            "Enter your choice: ",
            ["1", "2", "3", "4"]
        )

        if choice == "1":

            basic_calculator()

        elif choice == "2":

            currency_converter()

        elif choice == "3":

            unit_converter()

        elif choice == "4":

            print("\nThank you for using the calculator!")
            print("Program terminated successfully.")

            break


# -------------------- PROGRAM EXECUTION --------------------

if __name__ == "__main__":

    main()