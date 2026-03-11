print("\nWelcome to interactive personal data collector!\n" 
"\nThis project is about personal data collecter.")

name = str((input("Enter Your Name: ")))
age = int(input("Enter Your Age: "))
if age < 0:
    print("Enter valid age.")        
height = float(input("Enter Your Height in meters: "))
num = int(input("Enter Your Favourite Number: "))

from datetime import datetime
current_year = datetime.now().year
birth_year = current_year - age 

print("\nThank you! Here is the information we collected:\n")
print(f"Name: {name} (Type: {type(name)} Memory Address: {id(name)})")
print(f"Age: {age} (Type: {type(age)} Memory Address: {id(age)})")
print(f"Height: {height} (Type: {type(height)} Memory Address: {id(height)})")
print(f"Number: {num} (Type: {type(num)} Memory Address: {id(num)})\n")
print(f"Your birth year is approximately:{birth_year} (based on your age of {age})")
print("\nThank you for using the personal data collector.Goodbye!\n")



