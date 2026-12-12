try:
    num1 = int(input("Enter your first number: "))
    num2 = int(input("Enter your second number:"))
    result = num1 / num2
    print("The result is: ", result)

except ZeroDivisionError:
    print("Error, cannot divide by zero. Please enter a valid number.")
except ValueError:
    print("Error, please enter a valid number.")
except :
    print("Wrong input")
else:
    print("No exceptions")
finally:
    print("This will always execute, regardless of whether an exception occurred or not.")