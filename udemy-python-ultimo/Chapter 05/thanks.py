"""Chapter 05 - Generate a thank you letter from user input."""

def main():
    """Prompt user for input and print a thank you letter."""
    print("What is the name of the gift giver?")
    name = str(input())
    print("What is the present they gave you?")
    present = str(input())
    print("How old were you on your birthday?")
    age = int(input())
    print("What is your name?")
    your_name = str(input())
    print("Dear " + name + ", ")
    print("")
    print("Thank you for the " + present + ". ")
    print("I really like it. I can't believe ")
    print("I am already " + str(age) + " years old, but ")
    print("it does not feel much different than being ")
    print(str(age-1) + ".")
    print("")
    print("Sincerely,")
    print("")
    print(your_name)


if __name__ == "__main__":
    main()
