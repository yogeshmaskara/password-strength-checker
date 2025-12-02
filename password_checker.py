print("=== Password Strength Checker ===")

password = input("Enter password: ")

strength = 0

if len(password) >= 8:
    strength += 1

if any(c.isdigit() for c in password):
    strength += 1

if any(c.isupper() for c in password):
    strength += 1

if any(c.islower() for c in password):
    strength += 1

if any(c in "!@#$%^&*()_+-=<>?/[]{}" for c in password):
    strength += 1

# Result
if strength == 5:
    print("\nPassword Strength: STRONG")
elif 3 <= strength < 5:
    print("\nPassword Strength: MODERATE")
else:
    print("\nPassword Strength: WEAK")
