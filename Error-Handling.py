
print("\n---Recording User Records---\n")
try:
    username = input("Enter username: ")
    if username.strip() == "":
        raise ValueError

    user_age = int(input("Enter user's age: "))
    if user_age <= 0:
        raise ValueError

    with open("records.txt", "a") as file:
        file.write(f"Username: {username},  Age: {user_age}\n")

except ValueError as ve:
        print(f"\nError! Username and age must be valid (positive integer).\n")


try:

    print("\n---Current User Records---\n")
    with open("records.txt", "r") as file:
        records = file.readlines()
        for record in records:
            print(record.strip())

except FileNotFoundError:
    print("No records found.")

finally:    
    print("\n---System complete---")