import random

alphabet = (
    "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    "abcdefghijklmnopqrstuvwxyz"
    "123456789"
    "!@#$%^&*-_+=/|?<>[]{}~`:;'\",."
)


def password_generator():
    while True:
        try:
            numcharacter = int(input(
                "How many characters do you want (at least 12)? "
            ))
            if numcharacter >= 12:
                break
            print("Choose at least 12 characters!")
        except ValueError:
            print("Please enter a whole number.")

    password = [
        random.choice("ABCDEFGHIJKLMNOPQRSTUVWXYZ"),
        random.choice("abcdefghijklmnopqrstuvwxyz"),
        random.choice("123456789"),
        random.choice("!@#$%^&*-_+=/|?<>[]{}~`:;'\",.")
    ]

    for i in range(numcharacter - 4):
        password.append(random.choice(alphabet))

    random.shuffle(password)
    return "".join(password)


def password_strenght(checkpass):
    score = 0

    if len(checkpass) >= 12:
        score += 1
    if any(char.isupper() for char in checkpass):
        score += 1
    if any(char.islower() for char in checkpass):
        score += 1
    if any(char.isdigit() for char in checkpass):
        score += 1
    if any(not char.isalnum() for char in checkpass):
        score += 1

    if score <= 2:
        return "weak"
    elif score <= 4:
        return "medium"
    return "strong"


def check_password(strength):
    if strength != "strong":
        print("Your password is not strong enough.")
        print("We will generate a new password for you.")
        return False
    return True


def caeser_sipher(password):
    yesorno = input(
        "Do you want to use Caesar Cipher? (yes/no): "
    ).strip().lower()

    if yesorno == "yes":
        shift = int(input("Enter the shift number: "))
        encrypted_password = ""

        for char in password:
            if char.isupper():
                new_index = (ord(char) - ord("A") + shift) % 26
                encrypted_password += chr(new_index + ord("A"))
            elif char.islower():
                new_index = (ord(char) - ord("a") + shift) % 26
                encrypted_password += chr(new_index + ord("a"))
            else:
                encrypted_password += char

        return encrypted_password

    return password


def insert_pass():
    return input("Insert your password: ")
