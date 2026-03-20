while True:
    print("\nSimple Calculator")
    print("Available Operations:")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Power")
    print("6. Modulus")
    print("7. Exit")

    choice = input("Enter your choice (1-7): ").strip()
    
    if choice == '7':
        print("Exiting the calculator...")
        break
    
    if choice not in ['1', '2', '3', '4', '5', '6']:
        print("Invalid choice. Please select a valid option.")
        continue
    
    try:
        a = float(input("Enter the first number: ").strip())
        b = float(input("Enter the second number: ").strip())
    except ValueError:
        print("Invalid input. Please enter numeric values.")
        continue
    
    if choice == '1':
        print("The result is:", a + b)
    
    elif choice == '2':
        print("The result is:", a - b)
    
    elif choice == '3':
        print("The result is:", a * b)
    
    elif choice == '4':
        if b == 0:
            print("Division by zero is not allowed.")
        else:
            print("The result is:", a / b)
    
    elif choice == '5':
        print("The result is:", a ** b)
    
    elif choice == '6':
        if b == 0:
            print("Modulus by zero is not allowed.")
        else:
            print("The result is:", a % b)