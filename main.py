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