import random
import string


def get_password_length() -> int:
    """Prompt the user for a valid positive password length."""
    while True:
        raw_input = input("Enter password length (minimum 4): ").strip()
        try:
            length = int(raw_input)
            if length < 4:
                print("Please enter a length of at least 4 so all character types can be included.")
                continue
            return length
        except ValueError:
            print("Invalid input! Please enter a whole number.")


def generate_password(length: int) -> str:
    """Generate a random password containing letters, numbers, and symbols."""
    letters = string.ascii_letters
    digits = string.digits
    symbols = string.punctuation

    # Ensure at least one character from each category is present
    password_chars = [
        random.choice(letters),
        random.choice(digits),
        random.choice(symbols),
    ]

    all_chars = letters + digits + symbols
    remaining_count = length - len(password_chars)

    for _ in range(remaining_count):
        password_chars.append(random.choice(all_chars))

    # Shuffle so predictable positions aren't obvious
    random.shuffle(password_chars)
    return "".join(password_chars)


def main() -> None:
    print("=== Password Generator ===")
    while True:
        length = get_password_length()
        password = generate_password(length)
        print(f"Generated Password: {password}\n")

        choice = input("Generate another password? (y/n): ").strip().lower()
        if choice != "y":
            print("Exiting Password Generator. Stay safe!")
            break


if __name__ == "__main__":
    main()