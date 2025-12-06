choice = input("Are you entering Celsius (C) or Fahrenheit (F)? ").strip().upper()

if choice == "C":
    c = float(input("Enter temperature in Celsius: "))
    f = (c * 9/5) + 32
    print("Temperature in Fahrenheit:", f)

elif choice == "F":
    f = float(input("Enter temperature in Fahrenheit: "))
    c = (f - 32) * 5/9
    print("Temperature in Celsius:", c)

else:
    print("Invalid choice. Please enter C or F.")
