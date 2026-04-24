import re

# Function to check password strength
def is_strong_password(password):
    if len(password) < 8:
        return "Password must be at least 8 characters long"
    if not re.search(r"[A-Z]", password):
        return "Password must contain at least one uppercase letter"
    if not re.search(r"[a-z]", password):
        return "Password must contain at least one lowercase letter"
    if not re.search(r"[0-9]", password):
        return "Password must contain at least one digit"
    if not re.search(r"[!@#$%^&*()_+]", password):
        return "Password must contain at least one special character"
    return "Valid"

# Function for authentication
def authenticate():
    # Let the user set their own password
    stored_password = input("Set your password: ").strip()

    # Check strength before accepting
    strength = is_strong_password(stored_password)
    if strength != "Valid":
        print("Weak Password:", strength)
        return

    print("Password set successfully ✅")

    attempts = 3
    while attempts > 0:
        password = input("Enter password to login: ").strip()

        if password == stored_password:
            print("Login Successful ✅")
            return
        else:
            attempts -= 1
            print(f"Incorrect password! Attempts left: {attempts}")

    print("Account Locked ❌")

# Run program
authenticate()