import re
import getpass

# Load common passwords from file
def load_common_passwords():
    try:
        with open("common_passwords.txt", "r") as file:
            return set(line.strip() for line in file)
    except FileNotFoundError:
        return set()

# Estimate crack time
def estimate_crack_time(password):
    charset = 0

    if any(c.islower() for c in password):
        charset += 26
    if any(c.isupper() for c in password):
        charset += 26
    if any(c.isdigit() for c in password):
        charset += 10
    if any(c in "!@#$%^&*(),.?\":{}|<>" for c in password):
        charset += 32

    combinations = charset ** len(password)
    guesses_per_second = 1_000_000_000

    seconds = combinations / guesses_per_second

    if seconds < 60:
        return f"{seconds:.2f} seconds"
    elif seconds < 3600:
        return f"{seconds/60:.2f} minutes"
    elif seconds < 86400:
        return f"{seconds/3600:.2f} hours"
    elif seconds < 31536000:
        return f"{seconds/86400:.2f} days"
    else:
        return f"{seconds/31536000:.2f} years"

# Check password strength
def check_password_strength(password):
    score = 0
    feedback = []

    common_passwords = load_common_passwords()

    # Check if password is common
    if password.lower() in common_passwords:
        return "Weak", ["This is a very common password. Choose a unique one."]

    # Length
    if len(password) >= 8:
        score += 1
    else:
        feedback.append("Password should be at least 8 characters long.")

    # Uppercase
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("Add at least one uppercase letter.")

    # Lowercase
    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("Add at least one lowercase letter.")

    # Numbers
    if re.search(r"[0-9]", password):
        score += 1
    else:
        feedback.append("Include at least one number.")

    # Special characters
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1
    else:
        feedback.append("Add at least one special character.")

    # Final strength
    if score <= 2:
        strength = "Weak"
    elif score <= 4:
        strength = "Medium"
    else:
        strength = "Strong"

    return strength, feedback


# ===== MAIN PROGRAM =====
password = getpass.getpass("Enter your password: ")

strength, feedback = check_password_strength(password)

print(f"\nPassword Strength: {strength}")

if feedback:
    print("\nSuggestions:")
    for tip in feedback:
        print(f"- {tip}")

# Crack time
crack_time = estimate_crack_time(password)
print(f"\nEstimated Crack Time: {crack_time}")
