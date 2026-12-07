"""Chapter 06 - Calculate gross pay with overtime using if statements."""

def main():
    """Prompt user for hours worked and calculate gross pay."""
    hours_worked = int(input("Enter hours worked: "))
    rate = 25.00
    if hours_worked > 40:
        gross_pay = (40 * rate) + ((hours_worked - 40) * (rate * 1.5))
    else:
        gross_pay = hours_worked * rate
    print("Gross pay: " + str(gross_pay))


if __name__ == "__main__":
    main()
