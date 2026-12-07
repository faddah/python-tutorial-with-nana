"""Calculate the average of grades entered by the user."""

average = 0.0
total = 0
count = 0


# print("Enter a grade ('end' to quit): ")
# grade = input()
# while grade != "end":
#     total = total + float(grade)
#     count = count + 1
#     print("Enter a grade ('end' to quit): ")
#     grade = input()
#     if isinstance(grade, str):
#         grade = grade.lower()
#         if grade != "end":
#             print("Invalid input. Please enter a numeric grade or 'end' to quit.")
#             grade = input()
#     if not grade.isnumeric() and grade != "end":
#         print("Invalid input. Please enter a numeric grade or 'end' to quit.")
#         grade = input()
# average = total / count
# print("Average grade: " + str(average))

while True:
    print("Enter a grade ('end' to quit): ")
    grade = input().strip().lower()

    if grade == "end":
        break

    try:
        number = float(grade)
    except ValueError:
        print("Invalid input. Please enter a numeric grade or 'end' to quit.")
        continue

    if not 0 <= number <= 100:
        print("Invalid input. Please enter a numeric grade or 'end' to quit.")
        continue

    total = total + number
    count = count + 1

if count > 0:
    average = total / count
    print("Average grade: " + str(average))
else:
    print("No grades were entered.")
