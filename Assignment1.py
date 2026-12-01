name=input("enter your name: ")
age=int(input("enter your age: "))
college=input("enter your college name: ")
course=input("enter your course: ")
city=input("enter city: ")
print("====================")
print("MY INTRODUCTION")
print("====================")
print("Name:",name)
print("Age:",age)
print("College:",college)
print("Course:",course)
print("City:",city) 
print("\n===== CONVERTER =====")
print("1. Kilometers to Miles")
print("2. Celsius to Fahrenheit")
print("3. Rupees to Dollars (example rate)")
print("4. Dollars to Rupees (example rate)")
choice=int(input("enter your choice"))
if choice==1:
    km=int(input("enter distance in kilometers"))
    miles = km * 0.621371
    print("distance in miles",miles)
elif choice == 2:
    celsius = float(input("Enter temperature in Celsius: "))
    fahrenheit = (celsius * 9/5) + 32
    print("Temperature in Fahrenheit:", round(fahrenheit, 2))

elif choice == 3:
    rupees = float(input("Enter amount in rupees: "))
    dollars = rupees / 90
    print("Amount in dollars:", round(dollars, 2))

elif choice == 4:
    dollars = float(input("Enter amount in dollars: "))
    rupees = dollars * 90
    print("Amount in rupees:", round(rupees, 2))

else:
    print("Invalid choice! Please select between 1 and 4.")

print("\nThank you!")
