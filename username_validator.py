def username_validator(username):

    if len(username)<6:
        return "The username should contain atleast 6 characters"
    if len(username)>15:
        return "The length of the username should not exceed 15 characters"
    if username[0].isdigit():
        return "Username must not start with a digit"
    for char in username:
        if not (char.isalnum() or char == '_'):
            return "Username can contain only letters, digits, and underscore"
    return "Valid Username"

username = input("Enter the username : ")
result = username_validator(username)
print(result)
        
        
