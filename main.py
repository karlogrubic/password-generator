import random
import secrets
import functions

while True:
    try:
        length = int(input("Enter the length of the password(minimum is 4): "))
    except (ValueError, TypeError):
        print("You did not enter a whole positive number bigger than three.")
        continue
    if length < 4:
        print("You did not enter a whole positive number bigger than three.")
        continue
    break

while True:
    type_chars = input(
        "Enter the type of characters you want "
        "(upper case letters(1), lower case letters(2), numbers(3), special characters(4)), "
        "for example 124 is Aa!: "
    )

    valid = all(c in "1234" for c in type_chars)
    if not valid or type_chars == "":
        print("You did not enter numbers from one to four with no spacing in-between.")
        continue
    break

password = ""

for el in random.sample(type_chars, len(type_chars)):
    password += functions.rand_char(el)

while len(password) < length:
    password += functions.rand_char(secrets.choice(type_chars))

pwd_list = list(password)
random.shuffle(pwd_list)
password = "".join(pwd_list)

print(password)