import passgen


def main():
    password = passgen.insert_pass()

    strength = passgen.password_strenght(password)

    print("Password strength:", strength)

    while not passgen.check_password(strength):
        password = passgen.password_generator()
        strength = passgen.password_strenght(password)

    final_password = passgen.caeser_sipher(password)

    print("Your final password is:", final_password)


if __name__ == "__main__":
    main()
