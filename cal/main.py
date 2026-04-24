import math

print("Scientific Calculator with Error Analysis")

print("\nChoose Operation:")
print("1. Addition")    
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")
print("5. Sin")
print("6. Cos")
print("7. Log")

choice = int(input("Enter choice: "))

if choice in [1,2,3,4]:
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))

    if choice == 1:
        result = a + b
    elif choice == 2:
        result = a - b
    elif choice == 3:
        result = a * b
    elif choice == 4:
        result = a / b

    print("Result =", result)

elif choice == 5:
    x = float(input("Enter value: "))
    print("Result =", math.sin(x))

elif choice == 6:
    x = float(input("Enter value: "))
    print("Result =", math.cos(x))

elif choice == 7:
    x = float(input("Enter value: "))
    print("Result =", math.log(x))

# Error Analysis
print("\n--- Error Analysis ---")
true_value = float(input("Enter true value: "))
approx_value = float(input("Enter approximate value: "))

absolute_error = abs(true_value - approx_value)
relative_error = absolute_error / true_value
percentage_error = relative_error * 100

print("Absolute Error:", absolute_error)
print("Relative Error:", relative_error)
print("Percentage Error:", percentage_error, "%")