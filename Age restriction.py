First_name = input("Enter patient's first name: ")
Last_name = input("Enter patient's last name: ")

print("\n=== Hospital Check-In ===")
print("First name:", First_name)
print("Last name:", Last_name)

# Age calculator
birth_year = input("Enter birth year: ")
age = 2026 - int(birth_year)

print("Age:", age, "years old")

# Age restriction (Adult ward shoukd be 18+).
if age >= 18:
    print("Patient admitted in adult ward .")
else:
    print("Patient assigned to Pediatric Ward.")