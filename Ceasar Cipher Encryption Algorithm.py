# Caesar Cipher Program
def encrypt(text, shift):
    result = ""
    for char in text:
        if char.isalpha():  # Only shift letters
            shift_base = 65 if char.isupper() else 97
            result += chr((ord(char) - shift_base + shift) % 26 + shift_base)
        else:
            result += char  # Keep spaces, numbers, symbols as they are
    return result

def decrypt(text, shift):
    return encrypt(text, -shift)  # Just reverse the shift

# Main program
message = input("Enter the message: ")
shift = int(input("Enter numbers you want to shift: "))

encrypted = encrypt(message, shift)
decrypted = decrypt(encrypted, shift)

print("Encrypted:", encrypted)
print("Decrypted:", decrypted)
