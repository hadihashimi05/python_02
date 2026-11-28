#!/usr/bin/env python3

def garden_operations(operation_number: int) -> None:
  if operation_number == 0:
    int("abc")
  elif operation_number == 1:
    10 / 0
  elif operation_number == 2:
    open("/non/existent/file")
  elif operation_number == 3:
    "5" + 5

def test_error_type() -> None:
  print("=== Garden Error Type Demo ===")

  for i in range(5):
    print(f"Testing operation {i}...")
    try:
      garden_operations(i)
      print("Operation completed successfuly")
    except ValueError as e:
      print(f"Caught ValueError: {e}")
    except ZeroDivisionError as e:
      print(f"Caught ZeroDivisionError: {e}")
    except FileNotFoundError as e:
      print(f"Caught FileNotFoundError: {e}")
    except TypeError as e:
      print(f"Caught TypeError: {e}")
  
  print("\nAll error type tested successfuly!")

if __name__ == "__main__":
  test_error_type()