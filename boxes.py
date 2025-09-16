import math
items = int(input("How many items do you need? "))
pitem = int(input("How many items will you put in each box? "))

total = math.ceil(items / pitem)

print(f"For {items} items, packing {pitem} items in each box, you will need {total} boxes.")