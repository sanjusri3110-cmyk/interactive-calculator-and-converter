# Interactive Calculator & Unit Converter

**Project 01 – Python Programming**  
A beginner-friendly, menu-driven command-line application built with Python.

## Project Overview

The Interactive Calculator & Unit Converter performs basic arithmetic, converts common measurement units, and converts between a small set of currencies using editable example exchange rates. The program repeatedly displays its menu until the user chooses **Quit**.

This project follows the requirements in the InternCircle Project 01 learner guide.

## Features

### 1. Arithmetic calculator
- Addition
- Subtraction
- Multiplication
- Division
- Division-by-zero protection

### 2. Unit converter
| Conversion | Formula / factor |
|---|---|
| Kilometres → Miles | km × 0.621371 |
| Miles → Kilometres | miles ÷ 0.621371 |
| Celsius → Fahrenheit | (°C × 9/5) + 32 |
| Fahrenheit → Celsius | (°F − 32) × 5/9 |
| Kilograms → Pounds | kg × 2.20462 |
| Pounds → Kilograms | pounds ÷ 2.20462 |

### 3. Currency converter
The program supports **USD, INR, EUR, GBP, JPY, AUD, and CAD**. It converts through USD using the `CURRENCY_TO_USD` dictionary in `calculator.py`.

> **Important:** The currency values are static demonstration rates, not live exchange rates. Update the dictionary with current rates before relying on the results. Do not use these sample values for financial transactions.

### 4. Input validation
- Rejects blank and non-numeric number inputs.
- Rejects `NaN` and infinite values.
- Re-prompts when a menu choice or currency code is invalid.
- Prevents division by zero from crashing the program.

## Requirements

- Python **3.10 or newer**
- VS Code, IDLE, or another Python editor
- No third-party packages are required.

## Project files

```text
Interactive-Calculator-Unit-Converter/
├── calculator.py
└── README.md
```

## How to run

1. Install Python 3.10 or newer.
2. Download or clone this project.
3. Open the project folder in VS Code or a terminal.
4. Run:

```bash
python calculator.py
```

On some systems, use:

```bash
python3 calculator.py
```

## Main menu

```text
MAIN MENU
1. Add
2. Subtract
3. Multiply
4. Divide
5. Unit Converter
6. Currency Converter
7. Quit
```

Choose an option by entering its number and follow the prompts.

## Example run

```text
MAIN MENU
1. Add
2. Subtract
3. Multiply
4. Divide
5. Unit Converter
6. Currency Converter
7. Quit

Choose an option (1-7): 1
Enter the first number: 50
Enter the second number: 25

Result: 50 + 25 = 75
```

## Code organization

| Function / component | Purpose |
|---|---|
| `read_number()` | Repeatedly reads and validates a finite number |
| `read_choice()` | Validates menu selections |
| `add()`, `subtract()`, `multiply()`, `divide()` | Perform arithmetic |
| Unit conversion functions | Convert distance, temperature, and weight |
| `unit_converter_menu()` | Displays and runs unit conversions |
| `currency_converter_menu()` | Converts using the configured static rates |
| `main()` | Controls the main menu loop |

Conversion factors are kept in dictionaries near the top of the source file so they can be updated in one place.

## Suggested test checklist

| Test | Input / action | Expected behaviour |
|---|---|---|
| Addition | 50 and 25 | Displays 75 |
| Subtraction | 50 and 25 | Displays 25 |
| Multiplication | 5 and 4 | Displays 20 |
| Division | 20 and 4 | Displays 5 |
| Division by zero | 20 and 0 | Displays a clear error message |
| Invalid number | Enter `hello` | Displays a validation message and asks again |
| Empty number | Press Enter without a value | Asks for a number again |
| Distance conversion | 1 km to miles | Displays approximately 0.621371 miles |
| Temperature conversion | 0°C to °F | Displays 32°F |
| Weight conversion | 1 kg to pounds | Displays approximately 2.20462 pounds |
| Invalid menu option | Enter an unsupported option | Displays a validation message |
| Quit | Select 7 | Displays goodbye message and exits |

Run these checks in the terminal before submission and capture a screenshot of a successful run if required.

## Concepts demonstrated

- Variables and numeric data types
- Functions and modular programming
- Dictionaries
- `if` / `elif` / `else` statements
- `while` loops
- `try` / `except` exception handling
- User input and formatted output

## Limitations and future improvements

- Currency conversion currently uses sample rates entered in the source code; it does not fetch live exchange rates.
- The application runs in the terminal and does not include a graphical user interface.
- Future improvements could include live exchange-rate data, more unit categories, conversion history, and a GUI.

## Submission

Submit the `calculator.py` source file and this README file, along with the project report if requested. Add a screenshot of the program running if your task portal accepts optional evidence.

---
**Project:** Interactive Calculator & Unit Converter  
**Language:** Python  
**Project type:** Command-line application
