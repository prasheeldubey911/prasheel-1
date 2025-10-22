# Define basic functions
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    # Basic error handling for division by zero
    if b == 0:
        return "Error: Cannot divide by zero"
    return a / b

# Main logic
print("Select operation:")
print("1. Add")
print("2. Subtract")
print("3. Multiply")
print("4. Divide")

while True:
    choice = input("Enter choice (1/2/3/4): ")

    if choice in ('1', '2', '3', '4'):
        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
        except ValueError:
            print("Invalid input. Please enter a number.")
            continue # Restart the loop

        result = None
        # Conditional statements (if/elif) to call the right function
        if choice == '1':
            result = add(num1, num2)
        elif choice == '2':
            result = subtract(num1, num2)
        elif choice == '3':
            result = multiply(num1, num2)
        elif choice == '4':
            result = divide(num1, num2)

        print(f"Result: {result}")

        # Ask if the user wants another calculation
        next_calculation = input("Do you want to continue? (yes/no): ")
        if next_calculation.lower() != "yes":
            break # Exit the while loop
    else:
        print("Invalid Input")