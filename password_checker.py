while True:
    password = input("Enter your password:")
    if len(password) < 8:
     print("weak password")
    elif len(password) < 12:
     print("medium password")
    else:
     print("strong password")
    has_uppercase = any(char.isupper() for char in password)
    has_lowercase = any(char.islower() for char in password)
    print("contains uppercase:", has_uppercase)
    print("contains lowercase:", has_lowercase)
    has_digit = any(char.isdigit() for char in password)
    print("contains digit:", has_digit)
    has_special = any(not char.isalnum() for char in password)
    print("contains special character:", has_special)
    score = 0
    if len(password) >= 8:
        score += 1
        if has_lowercase:
            score += 1
        if has_uppercase:
            score += 1
        if has_digit:
            score += 1
        if has_special:
            score +=1
        print("password security score:", score, "/5")
        if score <= 2:
            print(" is weak. Try adding uppercase letters, numbers and special characters.")
        elif score <= 4:
            print("Your password is fairly strong. You can improve it further.")
        else:
            print("Excellent! Your password is very strong.")
    again = input("Do you want to check another password? (yes/no): ") .lower()
    if again != "yes":
        print("Thank you for using Password Checker!")
        break



        









