history = []
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b
    
def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return None
    return a / b
    
def show_menu():
    print("\n" + "=" * 35)
    print("       SMART CALCULATOR")
    print("=" * 35)
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. View History")
    print("6. Exit")
    print("=" * 35)

def main():

    print("\nWelcome to Smart Calculator!")

    while True:

        show_menu()

        choice = input("Enter your choice (1-6): ").strip()

        if choice == "6":
            print("\nThank you for using Smart Calculator!")
            print("Goodbye!")
            break
        if choice == "5":
            if history:
                print("\n--- Calculation History ---")
                for item in history:
                    print(item)
            else:
                print("\nNo calculations available yet.")
            continue

        if choice not in ["1", "2", "3", "4"]:
            print("\nInvalid choice! Please select 1-6.")
            continue

        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))

        except ValueError:
            print("\nInvalid input! Please enter numbers only.")
            continue
        if choice == "1":
            result = add(num1, num2)
            operator = "+"

        elif choice == "2":
            result = subtract(num1, num2)
            operator = "-"

        elif choice == "3":
            result = multiply(num1, num2)
            operator = "*"

        else:
            result = divide(num1, num2)
            operator = "/"

        if result is None:
            print("\nError: Cannot divide by zero!")

        else:
            print(f"\nResult: {num1:g} {operator} {num2:g} = {result:g}")

            history.append(
                f"{num1:g} {operator} {num2:g} = {result:g}"
            )


# Run the program
if __name__ == "__main__":
    main()
