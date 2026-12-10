"""
Interactive Calculator & Unit Converter
Project 01 - Python Programming

Features:
- Addition, subtraction, multiplication and division
- Unit conversions: km/miles, Celsius/Fahrenheit, kg/pounds
- Currency conversion using editable example exchange rates
- Input validation (invalid, blank, NaN and infinite values are rejected)
- Menu repeats until the user chooses Quit

Run:
    python calculator.py   (use the name you saved the file as)

Note:
Currency rates below are sample/static rates for demonstrating the project.
Update them before using the currency converter for real transactions.
"""

import math


# Conversion factors requested in the learner guide.
CONVERSION_FACTORS = {
    "km_to_miles": 0.621371,
    "kg_to_pounds": 2.20462,
}

# Example rates: value of one unit of each currency in USD.
# These are demonstration values, NOT live exchange rates.
# Update this dictionary when you need newer rates.
CURRENCY_TO_USD = {
    "USD": 1.00,
    "INR": 1 / 83.50,
    "EUR": 1.08,
    "GBP": 1.27,
    "JPY": 1 / 150.00,
    "AUD": 0.66,
    "CAD": 0.74,
}


def read_number(prompt, minimum=None):
    """Read a finite number and keep asking until the input is valid."""
    while True:
        raw_value = input(prompt).strip()

        if not raw_value:
            print("Input cannot be empty. Please enter a number.")
            continue

        try:
            number = float(raw_value)
            if not math.isfinite(number):
                print("Please enter a finite number (not infinity or NaN).")
                continue
            if minimum is not None and number < minimum:
                print(f"Value cannot be less than {minimum:g}.")
                continue
            return number
        except ValueError:
            print("Invalid input. Enter a number, for example 12 or 3.5.")


def read_choice(prompt, valid_choices):
    """Read a menu choice and validate it."""
    while True:
        choice = input(prompt).strip()
        if choice in valid_choices:
            return choice
        print("Invalid choice. Please select one of:", ", ".join(valid_choices))


# -------------------- Arithmetic operations --------------------

def add(a, b):
    """Return the sum of two numbers."""
    return a + b


def subtract(a, b):
    """Return the difference between two numbers."""
    return a - b


def multiply(a, b):
    """Return the product of two numbers."""
    return a * b


def divide(a, b):
    """Divide a by b, preventing division by zero."""
    if b == 0:
        return None
    return a / b


def arithmetic_menu(choice):
    """Perform the selected arithmetic operation."""
    operations = {
        "1": ("Addition", add, "+"),
        "2": ("Subtraction", subtract, "-"),
        "3": ("Multiplication", multiply, "*"),
        "4": ("Division", divide, "/"),
    }

    a = read_number("Enter the first number: ")
    b = read_number("Enter the second number: ")

    _, operation, symbol = operations[choice]
    result = operation(a, b)

    if result is None:
        print("Error: Cannot divide by zero.")
    elif not math.isfinite(result):
        print("Error: The result is too large.")
    else:
        print(f"\nResult: {a:.12g} {symbol} {b:.12g} = {result:.12g}")


# -------------------- Unit conversions --------------------

def km_to_miles(km):
    return km * CONVERSION_FACTORS["km_to_miles"]


def miles_to_km(miles):
    return miles / CONVERSION_FACTORS["km_to_miles"]


def celsius_to_fahrenheit(celsius):
    return (celsius * 9 / 5) + 32


def fahrenheit_to_celsius(fahrenheit):
    return (fahrenheit - 32) * 5 / 9


def kg_to_pounds(kg):
    return kg * CONVERSION_FACTORS["kg_to_pounds"]


def pounds_to_kg(pounds):
    return pounds / CONVERSION_FACTORS["kg_to_pounds"]


def unit_converter_menu():
    """Display and perform supported unit conversions."""
    conversions = {
        "1": ("Kilometres to Miles", km_to_miles, "Kilometres", "Miles"),
        "2": ("Miles to Kilometres", miles_to_km, "Miles", "Kilometres"),
        "3": ("Celsius to Fahrenheit", celsius_to_fahrenheit, "Celsius", "Fahrenheit"),
        "4": ("Fahrenheit to Celsius", fahrenheit_to_celsius, "Fahrenheit", "Celsius"),
        "5": ("Kilograms to Pounds", kg_to_pounds, "Kilograms", "Pounds"),
        "6": ("Pounds to Kilograms", pounds_to_kg, "Pounds", "Kilograms"),
    }

    print("\n--- Unit Converter ---")
    for key, (name, _, _, _) in conversions.items():
        print(f"{key}. {name}")

    choice = read_choice("Choose a conversion (1-6): ", tuple(conversions))
    _, conversion, from_unit, to_unit = conversions[choice]
    # Distance and weight cannot be negative; temperature cannot go below absolute zero.
    minimums = {"Celsius": -273.15, "Fahrenheit": -459.67}
    value = read_number(f"Enter value in {from_unit}: ", minimums.get(from_unit, 0))
    result = conversion(value)
    if not math.isfinite(result):
        print("Error: The result is too large.")
        return

    print(f"\n{value:.12g} {from_unit} = {result:.6g} {to_unit}")


# -------------------- Currency conversion --------------------

def currency_converter_menu():
    """Convert between currencies using the editable static rate table."""
    currencies = tuple(CURRENCY_TO_USD)

    print("\n--- Currency Converter ---")
    print("Available currencies:", ", ".join(currencies))
    print("Note: These are example rates stored in the program, not live rates.")

    while True:
        from_currency = input("Convert from (currency code): ").strip().upper()
        if from_currency in CURRENCY_TO_USD:
            break
        print("Unsupported currency. Choose from:", ", ".join(currencies))

    while True:
        to_currency = input("Convert to (currency code): ").strip().upper()
        if to_currency in CURRENCY_TO_USD:
            break
        print("Unsupported currency. Choose from:", ", ".join(currencies))

    amount = read_number(f"Enter amount in {from_currency}: ", 0)

    # Convert the source amount to USD, then from USD to the target currency.
    amount_in_usd = amount * CURRENCY_TO_USD[from_currency]
    converted_amount = amount_in_usd / CURRENCY_TO_USD[to_currency]

    if not math.isfinite(converted_amount):
        print("Error: The result is too large.")
        return

    print(
        f"\n{amount:,.2f} {from_currency} = "
        f"{converted_amount:,.2f} {to_currency}"
    )
    print("Reminder: Check current exchange rates before making a real payment.")


# -------------------- Main program --------------------

def main():
    """Display the main menu and run until the user chooses Quit."""
    print("=" * 48)
    print("       INTERACTIVE CALCULATOR & CONVERTER")
    print("=" * 48)

    while True:
        print("\nMAIN MENU")
        print("1. Add")
        print("2. Subtract")
        print("3. Multiply")
        print("4. Divide")
        print("5. Unit Converter")
        print("6. Currency Converter")
        print("7. Quit")

        choice = read_choice("Choose an option (1-7): ", ("1", "2", "3", "4", "5", "6", "7"))

        if choice in ("1", "2", "3", "4"):
            arithmetic_menu(choice)

        elif choice == "5":
            unit_converter_menu()

        elif choice == "6":
            currency_converter_menu()

        else:
            print("\nThank you for using the calculator. Goodbye!")
            break


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nInput closed. Goodbye!")
