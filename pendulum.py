import math
meters = float(input("What is the length of the pendulum in meters? "))

time = 2 * math.pi * (math.sqrt(meters / 9.81))

print(f"Time (seconds): {time:.2f}")

a = 1
b = 3
c = -2
result = a + b * 7 % 4 - c 
print(result)