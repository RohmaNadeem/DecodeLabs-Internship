import string
import secrets
 
 
def get_password_length():
    """Phase 1: Input - prompt and validate the desired password length."""
    while True:
        raw_value = input("Enter desired password length (minimum 8): ")
        try:
            length = int(raw_value)
        except ValueError:
            print("Invalid input. Please enter a whole number.\n")
            continue
 
        if length < 8:
            print("For basic security, length must be at least 8. Try again.\n")
            continue
 
        return length
 
 
def generate_password(length):
    """Phase 2: Process - build the character pool and select characters."""
    character_pool = string.ascii_letters + string.digits
 
    password_characters = [secrets.choice(character_pool) for _ in range(length)]
    password = "".join(password_characters)
 
    return password
 
 
def calculate_entropy(length, pool_size):
    """Phase 3: Output support - estimate password strength in bits."""
    entropy_bits = length * (pool_size).bit_length() - 1
    return entropy_bits if entropy_bits > 0 else 0
 
 
def main():
    print("=== DecodeLabs Random Password Generator ===\n")
 
    length = get_password_length()
    password = generate_password(length)
    pool_size = len(string.ascii_letters + string.digits)
 
    print(f"\nGenerated Password: {password}")
    print(f"Password Length: {length} characters")
    print(f"Character Pool Size: {pool_size} (letters + digits)")
    print(f"Estimated Entropy: ~{length * 5.95:.1f} bits")
 
 
if __name__ == "__main__":
    main()
 
