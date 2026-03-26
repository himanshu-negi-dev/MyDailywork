def calculate():
    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
    except ValueError:
        print("⚠️ Please enter valid numbers!")
        return

    print("\nChoose Operation:")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Modulus (%)")
    print("6. Power (^)")

    choice = input("Enter choice (1-6): ")

    if choice == "1":
        print(f"✅ Result: {num1} + {num2} = {num1 + num2}")

    elif choice == "2":
        print(f"✅ Result: {num1} - {num2} = {num1 - num2}")

    elif choice == "3":
        print(f"✅ Result: {num1} * {num2} = {num1 * num2}")

    elif choice == "4":
        if num2 != 0:
            print(f"✅ Result: {num1} / {num2} = {num1 / num2}")
        else:
            print("❌ Cannot divide by zero!")

    elif choice == "5":
        print(f"✅ Result: {num1} % {num2} = {num1 % num2}")

    elif choice == "6":
        print(f"✅ Result: {num1} ^ {num2} = {num1 ** num2}")

    else:
        print("⚠️ Invalid choice!")

# Loop for continuous use
while True:
    print("\n--- CALCULATOR ---")
    calculate()

    again = input("\nDo you want to calculate again? (y/n): ")
    if again.lower() != "y":
        print("👋 Exiting Calculator...")
        break