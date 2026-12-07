"""Chapter 06 - Recommend an activity based on temperature."""
message: str = "The recommended activity is "
print("Enter the temperature: ")
temp = int(input())
if temp > 85:
    message: str = message + "swimming."
elif temp >= 70:
    message: str = message + "tennis."
elif temp >= 32:
    message: str = message + "golf."
elif temp >= 0:
    message: str = message + "dancing."
else:
    message: str = message + "sitting by the fire."
print(message)
