import math
from datetime import datetime
date = datetime.now()
loop = "yes"


while loop == "yes":
    # input and calculations
    w = float(input("Enter the width of the tire in mm (ex 205): "))
    a = float(input("Enter the aspect ratio of the tire (ex 60): "))
    d = float(input("Enter the diameter of the wheel in inches (ex 15): "))
    v = math.pi * w * w * a * (w * a + 2540 * d) / (10000000000)

    print()
    print(f"The approximate volume is {v:.2f} liters")
    buy_tire = input("Do you want to buy tires with these dimensions? (yes/no): ")

    if buy_tire == "yes":
        phone = int(input("What is your phone number: "))
        with open ("volumes.txt", mode = "at") as vfile:
            print(f"{date:%Y-%m-%d}, {w:.0f}, {a:.0f}, {d:.0f}, {v:.2f}, {phone}", file = vfile)
        print("Thank you for shopping, you will recive a text with tire options in the dimentions you entered.")
        loop = "no"
    else:
        loop = input("Thank you for using the tire calculator, would you like to calculate another tire (yes/no): ")
        if loop == "no":
            print("Goodbye")