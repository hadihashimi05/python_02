
def input_temperature(temp_str: str) -> int:
  return int(temp_str)

def test_temperature() -> None:
  print("=== Garden Temperature ===\n")

  valid_data = "25"
  print(f"Input data is '{valid_data}'")
  temperature = input_temperature(valid_data)
  print(f"Temperature is now {valid_data}°C\n")

  invalid_data = "100"
  print(f"Input is '{invalid_data}'")
  try:
    temperature = input_temperature(invalid_data)
    print(f"Temperature is now {invalid_data}°C")
  except ValueError as e:
    print("Cought input_temperature error:", e)

  print("\nAll tests completed - program didn't crash!")

if __name__ == "__main__":
  test_temperature()

