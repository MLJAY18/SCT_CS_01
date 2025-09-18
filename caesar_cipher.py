# Caesar Cipher Program

def caesar_encrypt(text, shift):
    result = ""
    for char in text:
        if char.isalpha():  # Encrypt only alphabets
            shift_base = ord('A') if char.isupper() else ord('a')
            result += chr((ord(char) - shift_base + shift) % 26 + shift_base)
        else:
            result += char
    return result

def caesar_decrypt(text, shift):
    return caesar_encrypt(text, -shift)

# Main program
if __name__ == "__main__":
    print("=== Caesar Cipher Encryption & Decryption ===")
    choice = input("Do you want to (E)ncrypt or (D)ecrypt? ").strip().lower()
    message = input("Enter your message: ")
    shift = int(input("Enter shift value (e.g., 3): "))

    if choice == 'e':
        encrypted = caesar_encrypt(message, shift)
        print(f"Encrypted message: {encrypted}")
    elif choice == 'd':
        decrypted = caesar_decrypt(message, shift)
        print(f"Decrypted message: {decrypted}")
    else:
        print("Invalid choice! Please enter E or D.")
