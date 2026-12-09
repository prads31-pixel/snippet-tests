import re

def check_password_strength(password: str) -> bool:
    """
    Checks if the given password meets strong password criteria:
    - At least 8 characters long
    - Contains both uppercase and lowercase letters
    - Contains at least one digit (0-9)
    - Contains at least one special character
    """
    # 1. Check minimum length
    if len(password) < 8:
        return False

    # 2. Check for at least one uppercase letter
    if not re.search(r"[A-Z]", password):
        return False

    # 3. Check for at least one lowercase letter
    if not re.search(r"[a-z]", password):
        return False

    # 4. Check for at least one digit
    if not re.search(r"\d", password):
        return False

    # 5. Check for at least one special character
    if not re.search(r"[!@#$%^&*(),.?\":{}|<>_\-+=\[\]\\\/~`';]", password):
        return False

    return True


def main():
    user_password = input("Enter a password to check its strength: ")

    if check_password_strength(user_password):
        print("✅ Strong Password! Your password meets all security criteria.")
    else:
        print("❌ Weak Password! Please ensure your password meets all of the following:")
        print("   - At least 8 characters long")
        print("   - Contains both uppercase and lowercase letters")
        print("   - Contains at least one digit (0-9)")
        print("   - Contains at least one special character (e.g., !, @, #, $, %)")


if __name__ == "__main__":
    main()
