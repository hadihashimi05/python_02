#!/usr/bin/env python3

def input_temperature(temp_str: str) -> int:
  temp = int(temp_str)
  if temp > 40:
    raise ValueError(f"{temp}°c is too hot for plante (max 40°c)")
  if temp < 0:
    raise ValueError(f"{temp}°c is too cold for plante (min 0°c)")
  return temp

def test_temperature() -> None:
  print("=== Garden Temperature Checker ===\n")

  for data in ["25", "abc", "100", "-50"]:
    print(f"Input data is '{data}'")
    try:
      temperature = input_temperature(data)
      print(f"Temperature is now {temperature}°c")
    except ValueError as e:
      print("Caught input_temperature error:", e)
    print()

  print("All tests completed - program didn't crash!")

if __name__ == "__main__":
  test_temperature()