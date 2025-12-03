def validate_password(password):
    # Check minimum length
    if len(password) < 8:
        print("Password is too short. It must be at least 8 characters.")
    else:
        has_upper = False
        has_lower = False
        has_digit = False
        has_special = False

        special_characters = "!@#$%^&*()_+-=[]{},.<>?/|\\"

        for char in password:
            if char.isupper():
                has_upper = True
            elif char.islower():
                has_lower = True
            elif char.isdigit():
                has_digit = True
            elif char in special_characters:
                has_special = True

        if  password =="password":
            print("your password is too weak and you should not put password as 'password '")
        else:
            print("It is ok")
            
        

        if has_upper and has_lower and has_digit and has_special:
            print("Password is valid.")
        else:
            print("Password must contain at least one uppercase letter, one lowercase letter, one digit, and one special character.")

# Example usage
user_password = input("Enter a password: ")
validate_password(user_password)
