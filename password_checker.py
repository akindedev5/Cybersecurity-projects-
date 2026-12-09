password = input("Enter a password: ")

score = 0
tips = []

if len(password) >= 12:
    score += 2
elif len(password) >= 8:
    score += 1
else:
    tips.append("Use at least 8 characters (12+ is better)")

if any(c.islower() for c in password):
    score += 1
else:
    tips.append("Add a lowercase letter")

if any(c.isupper() for c in password):
    score += 1
else:
    tips.append("Add an uppercase letter")

if any(c.isdigit() for c in password):
    score += 1
else:
    tips.append("Add a number")

if any(not c.isalnum() for c in password):
    score += 1
else:
    tips.append("Add a special character (!@#$%)")

if password.lower() in ["password", "123456", "qwerty", "admin", "abc123"]:
    score = 0
    tips.append("This is a very common password")

if score <= 3:
    print("Weak password")
elif score <= 5:
    print("Medium password")
else:
    print("Strong password")

print("Score:", score, "/ 6")

if tips:
    print("\nTips to improve:")
    for tip in tips:
        print("-", tip)