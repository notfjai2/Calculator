from encodings.zlib_codec import zlib_encode
print("\n\n--------Calculator--------")
print("\nOptions:")

print("1. Addition\n2. Subtraction\n3. Multiplication\n4. Division\n5. Quit")
# Functions
def add(a,b):
  a = float(input("Number: "))
  b = float(input("Number: "))
  return a + b
def subtract(a, b):  
  a = float(input("Number: "))
  b = float(input("Number: "))
  return a - b
def multiplication(a, b):
  a = float(input("Number: "))
  b = float(input("Number: "))
  return a * b
def divide(a, b):
  try:
    a = float(input("Number: "))
    b = float(input("Number: "))
    return a / b
  except valueError:
    print("Please enter a valid number.")
  except ZeroDivisionError:
    print("Cannot divide with 0.")

user_choice = None
while user_choice != "5":
  user_choice = str(input("Choose from the options above."))
  if user_choice.lower() in ("1", "2", "3", "4", "5", "addition", "subtraction", "division", "quit"):
    continue
  else:
    print("Choose a valid options from above.")