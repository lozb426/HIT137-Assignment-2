# HIT137 Assignment 2 - Question 1
# Encryption and Decryption System

from pathlib import Path


def validate_shifts(shift1: int, shift2: int) -> None:
    """Ensure both shifts are non-negative integers."""

    for shift in (shift1, shift2):
        if type(shift) is not int or shift < 0:
            raise ValueError("Shift values must be non-negative integers.")


def get_shift_input(prompt: str) -> int:
    """Prompt until a valid non-negative integer is entered."""

    while True:
        try:
            value = int(input(prompt).strip())

            if value >= 0:
                return value

        except ValueError:
            pass

        print("Invalid input: Please enter a non-negative integer.")
def convert_encrypt(char):
    if 'a' <= char <= 'z':
        return ord(char) - 96
    elif 'A' <= char <= 'Z':
        return ord(char) - 38
    elif '0' <= char <= '9':
        return ord(char) + 5
    else:
        return char

def get_rules(shift1: int, shift2: int):
    """Define the five numerical character groups and shifts."""

    validate_shifts(shift1, shift2)

    return [
        (1, 14, shift1 * shift2),
        (15, 26, -(shift1 + shift2)),
        (27, 39, -shift1),
        (40, 52, shift2 * shift2),
        (53, 62, shift1 - shift2),
    ]
def num_to_char(n: int) -> str:
    if 1 <= n <= 26:
        return chr(ord('a') + n - 1)
    elif 27 <= n <= 52:
        return chr(ord('A') + n - 27)
    elif 53 <= n <= 62:
        return chr(ord('0') + n - 53)
    return str(n)

def transform_text(text, shift1, shift2, decrypt=False):
    """Transform characters within their individual groups."""

    rules = get_rules(shift1, shift2)
    transformed = []

    for char in text:
        x = convert_encrypt(char)

        if isinstance(x, int):
            for low, high, shift in rules:
                if low <= x <= high:
                    if decrypt:
                        shift = -shift

                    group_size = high - low + 1
                    wrapped = ((x - low + shift) % group_size) + low
                    transformed.append(num_to_char(wrapped))
                    break
        else:
            transformed.append(char)

    return "".join(transformed)


def encrypt_file(shift1: int, shift2: int,
                 input_path: str, output_path: str) -> None:
    """Read, encrypt and write the original text."""

    validate_shifts(shift1, shift2)

    with open(input_path, "r", encoding="utf-8", newline="") as file:
        original = file.read()

    encrypted = transform_text(original, shift1, shift2)

    with open(output_path, "w", encoding="utf-8", newline="") as file:
        file.write(encrypted)


def decrypt_file(shift1: int, shift2: int,
                 input_path: str, output_path: str) -> None:
    """Read, decrypt and write the encrypted text."""

    validate_shifts(shift1, shift2)

    with open(input_path, "r", encoding="utf-8", newline="") as file:
        encrypted = file.read()

    decrypted = transform_text(encrypted, shift1, shift2, decrypt=True)

    with open(output_path, "w", encoding="utf-8", newline="") as file:
        file.write(decrypted)


def verify_files(original_path: str, decrypted_path: str) -> bool:
    """Compare the complete original and decrypted files."""

    matches = Path(original_path).read_bytes() == Path(decrypted_path).read_bytes()

    if matches:
        print("Verification: Decryption successful.")
    else:
        print("Verification: Decryption unsuccessful.")

    return matches


def main():
    """Automatically encrypt, decrypt and verify the text."""

    shift1 = get_shift_input("Enter encryption number 1: ")
    shift2 = get_shift_input("Enter encryption number 2: ")

    script_dir = Path(__file__).resolve().parent
    original_path = str(script_dir / "raw_text.txt")
    encrypted_path = str(script_dir / "encrypted_text.txt")
    decrypted_path = str(script_dir / "decrypted_text.txt")

    encrypt_file(shift1, shift2, original_path, encrypted_path)
    print("Encryption completed.")

    decrypt_file(shift1, shift2, encrypted_path, decrypted_path)
    print("Decryption completed.")

    verify_files(original_path, decrypted_path)


if __name__ == "__main__":
    main()