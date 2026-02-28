import random
import string

def generate_password(length, use_digits=True, use_symbols=True):
    characters = string.ascii_letters 
    if use_digits:
        characters += string.digits
    if use_symbols:
        characters += string.punctuation
    password = ''.join(random.choice(characters) for i in range(length))
    return password

def main():
    print("--- Secure Password Generator ---")
    try:
        length = int(input("Enter the desired password length: "))
        if length < 4:
            print("Note: Passwords shorter than 4 characters are not very secure.")
        include_numbers = input("Include numbers? (y/n): ").lower() == 'y'
        include_symbols = input("Include symbols? (y/n): ").lower() == 'y'
        password = generate_password(length, include_numbers, include_symbols)
        print("\n" + "="*30)
        print(f"Generated Password: {password}")
        print("="*30)
    except ValueError:
        print("Invalid input! Please enter a whole number for the length.")

if __name__ == "__main__":
    main()