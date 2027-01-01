from app.core.security import hash_password, verify_password

# Original password
password = "ForensiX@2027"

# Generate hashed password
hashed = hash_password(password)

print("Original Password:", password)
print("Hashed Password:", hashed)

# Verify correct password
print("\nCorrect Password Test:", verify_password(password, hashed))

# Verify incorrect password
print("Wrong Password Test:", verify_password("WrongPassword123", hashed))