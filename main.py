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

#If block
if user_choice == 1:
  a = float(input("a: "))
  b = float(input("b: "))
  print(f"{a} + {b} = {add(a,b)}")

elif user_choice == 2:
  a = float(input("a: "))
  b = float(input("a: "))
  print(f"{a} - {b} = {subtract(a,b)}")

elif user_choice == 3:
  a = float(input("a: "))
  b = float(input("b: "))
  print(f"{a} × {b} = {multiply(a, b)}")

elif user_choice == 4:
  a = float(input("a: "))
  b = float(input("b: "))
  if b == 0:
    print("Cannot divide with 0. Please input greater than 0.")
  else:
    print(f"{a} ÷ {b} = {division(a, b)}")