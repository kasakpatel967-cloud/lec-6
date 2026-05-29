from cs50 import get_string
import re

# Get card number
number = get_string("Number: ")

# Check if input contains only digits and valid lengths
if not re.fullmatch(r"\d{13,16}", number):
    print("INVALID")

else:
    sum = 0
    length = len(number)

    # Luhn's Algorithm
    for i in range(length - 2, -1, -2):
        digit = int(number[i]) * 2

        if digit > 9:
            digit = digit // 10 + digit % 10

        sum += digit

    for i in range(length - 1, -1, -2):
        sum += int(number[i])

    # Validate card
    if sum % 10 == 0:

        # AMEX
        if length == 15 and (number[:2] == "34" or number[:2] == "37"):
            print("AMEX")

        # MASTERCARD
        elif length == 16 and int(number[:2]) in range(51, 56):
            print("MASTERCARD")

        # VISA
        elif (length == 13 or length == 16) and number[0] == "4":
            print("VISA")

        else:
            print("INVALID")

    else:
        print("INVALID")
