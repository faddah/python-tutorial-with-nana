"""Chapter 03, Exercise 1 - Print formatting examples."""
# Each `print()` statement prints a string to the console.
# The `end` parameter specifies what to print at the end of
# the string. By default, each print statement ends with
# a newline character (`\n`), but you can change it to an
# empty string or any other string. The `\t` character
# represents a tab space, and the `\n`character represents
# a new line.
print("hello,", end='')
print(" world!\n")
print("hello,\t\t\tworld!\n")
print("hello,\n\nworld!\n")
print("hello," + "\t\t\t" + "world!")
