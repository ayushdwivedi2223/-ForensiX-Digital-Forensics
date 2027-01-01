from app.core.security import (
    create_access_token,
    decode_access_token
)

data = {
    "sub": "1",
    "role": "investigator"
}

# Generate token
token = create_access_token(data)

print("JWT TOKEN GENERATED: SUCCESS")

# Verify token
decoded = decode_access_token(token)

print("JWT TOKEN VERIFIED: SUCCESS")
print("User ID:", decoded["sub"])
print("User Role:", decoded["role"])