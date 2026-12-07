"""Chapter 06 - Guessing game with three attempts."""


def main():
    """Run a three-attempt guessing game."""
    # answer = "Watson"
    # print("Here is a guessing game. You get three tries.")
    # print("What is the name of the computer that played on Jeopardy?")
    # response = input()
    # if response == answer:
    #     print("That is right!")
    # else:
    #     print("Sorry. Guess again: ")
    #     response = input()
    #     if response == answer:
    #         print("That is right!")
    #     else:
    #         print("Sorry. One more guess: ")
    #         response = input()
    #         if response == answer:
    #             print("That is right!")
    #         else:
    #             print("Sorry. No more guesses. The answer is " + answer + ".")
    answer = "Watson"
    print("Here is a guessing game. You get three tries.")
    print("What is the name of the computer that played on Jeopardy?")
    response = str(input())
    if response == answer:
        print("That is right!")
    else:
        print("Sorry. Guess again: ")
        response = str(input())
        if response == answer:
            print("That is right!")
        else:
            print("Sorry. One more guess: ")
            response = str(input())
            if response == answer:
                print("That is right!")
            else:
                print("Sorry. No more guesses. The answer is " + answer + ".")

if __name__ == "__main__":
    main()
