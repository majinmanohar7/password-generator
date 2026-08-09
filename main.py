import secrets
import string


def generate_password(length, use_numbers, use_symbols):
    characters = string.ascii_letters

    if use_numbers:
        characters += string.digits

    if use_symbols:
        characters += string.punctuation

    password = "".join(secrets.choice(characters) for _ in range(length))

    return password


def get_yes_no(question):
    while True:
        answer = input(question).strip().lower()

        if answer in ("y", "yes"):
            return True
        elif answer in ("n", "no"):
            return False
        else:
            print("Please enter Y or N.")


def main():
    print("=" * 40)
    print("       SECURE PASSWORD GENERATOR")
    print("=" * 40)

    while True:
        try:
            length = int(input("\nPassword length (8-64): "))

            if 8 <= length <= 64:
                break

            print("Please choose a length between 8 and 64.")

        except ValueError:
            print("Please enter a valid number.")

    use_numbers = get_yes_no("Include numbers? (Y/N): ")
    use_symbols = get_yes_no("Include symbols? (Y/N): ")

    password = generate_password(
        length,
        use_numbers,
        use_symbols
    )

    print("\n" + "=" * 40)
    print("Generated Password:")
    print(password)
    print("=" * 40)


if __name__ == "__main__":
    main()