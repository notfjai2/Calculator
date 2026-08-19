from encodings.zlib_codec import zlib_encode
print("\n\n--------Calculator--------")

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