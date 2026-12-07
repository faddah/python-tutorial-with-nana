"""Chapter 06 - Convert a numeric grade to a letter grade using if/elif/else."""

def main():
    """Prompt user for a numeric grade and print the corresponding letter grade."""
    grade = int(input("Enter a numeric grade: "))
    if grade >= 90:
        letter_grade = "A"
    elif grade >= 80:
        letter_grade = "B"
    elif grade >= 70:
        letter_grade = "C"
    elif grade >= 60:
        letter_grade = "D"
    elif grade <= 59:
        letter_grade = "F"
    else:
        print("Did not recognize input")
        return
    print("Your letter grade is " + letter_grade)


if __name__ == "__main__":
    main()
