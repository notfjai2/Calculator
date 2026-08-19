from encodings.zlib_codec import zlib_encode
print("\n\n--------Calculator--------")
print("\nOptions:")

print("1. Addition\n2. Subtraction\n3. Multiplication\n4. Division\n5. Quit")
# Functions
def add(a,b):
  try:
    a = float(input("Number: "))
    b = float(input("Number: "))
    return a + b
  except valueError:
    print("Please enter a valid number.")
def subtract(a, b):
  try:
    a = float(input("Number: "))
    b = float(input("Number: "))
    return a - b
  except valueError:
    print("Please enter a valid number.")
def multiplication(a, b):
  try:
    a = float(input("Number: "))
    b = float(input("Number: "))
    return a * b
  except valueError:
    print("Please enter a valid number.")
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
  user_choice = str(input("Choose: ")).lower()
  if user_choice != ("1", "2", "3", "4", "5", "addition", "subtraction", "division", "quit"):
    print("Please choose a valid option.")
    continue
    if user_choice in ("1", "addition"):  
      a = float(input("Number: "))
      b = float(input("Number: "))
      add(a, b)
    elif user_choice in ("2", "subtraction"):
      subtract(a, b)
    elif user_choice in ("3", "multiplication"):
      multiplication(a, b)
    elif user_choice in ("4", "division"):
      divide(a, b)
    elif user_choice in ("5", "quit"):
      print("Thank you!\nGood Bye!")
      break
    else:
      continue 
      print("Please choose a valid option.")
    