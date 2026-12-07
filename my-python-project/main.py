"""Module demonstrating Python built-in functions, type conversion, and control flow."""
import sys

print("some text")
input("enter a value")
set([1, 3, 4])
int("20")
"2, 3".split(", ")
"text".split()
[1, 2, 3].count(1)

# Built-in Python Functions

print("So long, suckers!")
input("Press enter to exit!")
print(set([1, 3, 4]))
print(int("20"))
print("2, 3".split(", "))
print("text".split())
print([1, 2, 3].count(1))



CALCULATION_TO_UNITS = 24 * 60 * 60
NAME_OF_UNIT = "seconds"


def days_to_units(num_of_days):
    """Convert days to units based on the global conversion factor.

    Args:
        num_of_days: Number of days to convert.

    Returns:
        A formatted string showing the conversion result.
    """
    return f"{num_of_days} days are {num_of_days * CALCULATION_TO_UNITS} {NAME_OF_UNIT}"


def validate_and_execute(data):
    """Validate user input and execute the days-to-units conversion.

    This function checks whether the user wants to exit, converts
    positive integer input to units, and handles invalid values.
    """
    if data["days"] in ("exit", "quit"):
        print("Exiting the program")
        sys.exit()
    try:
        user_input_number = int(data["days"])

        # we want to do conversion only for positive integers
        if user_input_number > 0:
            print(days_to_units(user_input_number))
        elif user_input_number == 0:
            print("you entered a 0, please enter a valid positive number")
        else:
            print("you entered a negative number, no conversion for you!")
    except ValueError:
        print("your input is not a valid number. Don't ruin my program!")


user_input = ""
while True:
    user_input = input(
        "Hey user, enter number of days and conversion unit (e.g. 5:hours) or 'exit' to quit:\n"
    )
    if user_input.lower() in ("exit", "quit"):
        print("Exiting the program")
        break
    days_and_unit = user_input.split(":")
    if len(days_and_unit) < 1 or days_and_unit[0] == "":
        print("Please provide a number of days before the colon.")
        continue
    # default unit if not provided
    unit = days_and_unit[1] if len(days_and_unit) > 1 else NAME_OF_UNIT
    days_and_unit_dictionary = {"days": days_and_unit[0].strip(), "unit": unit.strip()}
    print(days_and_unit_dictionary)
    validate_and_execute(days_and_unit_dictionary)

my_list = ["20", "30", "100"]
print(my_list[2])

my_dictionary = {"days": "20", "unit": "hours", "message": "all good!"}
print(my_dictionary["days"])
print(my_dictionary["unit"])
print(my_dictionary["message"])
