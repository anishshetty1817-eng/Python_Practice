def check_strong_password(password):
    has_upper = False
    has_lower = False
    has_digit = False
    has_special = False

    if len(password) <8:
        return "Password length should be atleast 8"
    for char in password:
        if char.isupper():
            has_upper = True
        elif char.islower():
            has_lower = True
        elif char.isdigit():
            has_digit = True
        else:
            has_special = True

    if not has_upper:
        return "Password must contain atleast one uppercase letter"
    elif not has_lower:
        return "Password must contain atleast one lowercase letter"
    elif not has_digit:
        return "Password must contain atleast one digit"
    elif not has_special:
        return "Password must contain atleast one special character"
    else:
        return "Strong Password"

password = input("Enter your password :")
result = check_strong_password(password)
print(result)
