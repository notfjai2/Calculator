print("\n\n--------Calculator--------")
# Functions
def add():
    return a + b
def subtract():
    return a - b
def multiplication():
  try:
    a = float(input("Number: "))
    b = float(input("Number: "))
    return a * b
  except ValueError:
    print("Please enter a valid number.")
def divide():
  try:
    a = float(input("Number: "))
    b = float(input("Number: "))
    return a / b
  except ValueError:
    print("Please enter a valid number.")
  except ZeroDivisionError:
    print("Cannot divide with 0.")

user_choice = None
while user_choice not in ("5", "quit"):
  print("\nOptions:")
  print("1. Addition\n2. Subtraction\n3. Multiplication\n4. Division\n5. Quit")
  user_choice = str(input("\nChoose: \n")).lower()
  if user_choice not in ("1", "2", "3", "4", "5", "addition", "subtraction", "multiplication", "division", "quit"):
    print("Please choose a valid option.")
    continue
  if user_choice in ("1", "addition"):
    try:
      a = float(input("Number: "))
      b = float(input("Number: "))
      print(add())
    except ValueError:
      print("Please enter a valid number.")
      a = float(input("Number: "))
      b = float(input("Number: "))
      print(add())
      continue
  elif user_choice in ("2", "subtraction"):
    try:
        a = float(input("Number: "))
        b = float(input("Number: "))
        print(subtract())
    except ValueError:
        a = float(input("Number: "))
        b = float(input("Number: "))
        print(subtract())
        print("Please enter a valid number.")
        continue
  elif user_choice in ("3", "multiplication"):
    try:
      a = float(input("Number: "))
      b = float(input("Number: "))
      print(multiplication())
    except ValueError:
      a = float(input("Number: "))
      b = float(input("Number: "))
      print(multiplication())
      print("Please enter a valid number.")
  elif user_choice in ("4", "division"):
    try:
      a = float(input("Number: "))
      b = float(input("Number: "))
      print(divide())
    except ValueError:
      a = float(input("Number: "))
      b = float(input("Number: "))
      print(divide())
      print("Please enter a valid number.")
    except ZeroDivisionError:
      a = float(input("Number: "))
      b = float(input("Number: "))
      print(divide())
      print("Cannot divide with 0.")
  elif user_choice in ("5", "quit"):
      print("\nThank you!\nGood Bye!")
      break