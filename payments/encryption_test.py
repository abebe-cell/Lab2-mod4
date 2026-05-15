from cryptography.fernet import Fernet

# Generate key
key = Fernet.generate_key()

print("KEY:")
print(key)

# Create cipher
cipher = Fernet(key)

# Data
card_number = b"4111-1111-1111-1111"

# Encrypt
encrypted_data = cipher.encrypt(card_number)

print("\nENCRYPTED:")
print(encrypted_data)

# Decrypt
decrypted_data = cipher.decrypt(encrypted_data)

print("\nDECRYPTED:")
print(decrypted_data.decode())