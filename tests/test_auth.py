from app.services.auth import hash_password, verify_password

password = "mypassword123"

# Hash password
hashed = hash_password(password)

print("Original Password:", password)
print("Hashed Password:", hashed)

# Verify correct password
result = verify_password(password, hashed)

print("Password Correct:", result)

# Verify incorrect password
result = verify_password("wrongpassword", hashed)

print("Wrong Password:", result)