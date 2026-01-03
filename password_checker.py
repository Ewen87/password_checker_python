password = input("Enter your password: ")

score = 0

if len(password) >= 8:
    score += 1

if any(char.isdigit() for char in password):
    score += 1

if any(char.isalpha() for char in password):
    score += 1

if any(char in "!@#$%^&*()-_=+[]{}|;:'\",.<>?/`~" for char in password):
    score += 1

if score <= 1:
    print("Weak password")
elif score == 2 or score == 3:
    print("average password")
else:
    print("Strong password")