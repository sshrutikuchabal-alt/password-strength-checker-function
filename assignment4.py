import string

def check_password_strength(password):
    if len(password) < 8:
        return "Weak Password: Must be at least 8 characters long"

    if not any(char.isdigit() for char in password):
        return "Weak Password: Must contain at least one digit"

    if not any(char in string.punctuation for char in password):
        return "Weak Password: Must contain at least one special character"

    return "Strong Password"


# Example usage
print(check_password_strength("Pass123"))        # Weak (length)
print(check_password_strength("Password"))       # Weak (digit & special char)
print(check_password_strength("Password1"))      # Weak (special char)
print(check_password_strength("Password@1"))     # Strong
