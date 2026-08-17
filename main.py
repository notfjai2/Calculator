print("\n---Calculator---")

#Functions
def add(a, b):
  return a + b
def subtract(a, b):
  return a - b
def multiply(a, b):
  return a * b
def division(a, b):
  if b == 0:
    print("Please only input greater than 0.")
  else:
    return a / b

#User choices
print("\n\nPlease choose the number.")
print("\n1. Addition\n2. Subtraction\n3. Multiplication\n4. Division")

# User input
user_choice = int(input("Operation: "))
