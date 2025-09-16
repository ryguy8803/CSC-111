from datetime import datetime 
date = datetime.now()
day_of_week = date.weekday()
discount = 0


subtotal = float(input("please enter the subtotal: "))
if day_of_week == 1 or day_of_week == 2:
    if subtotal >= 50:
       discount = subtotal * 0.10 
       print(f"Discount: ${discount:.2f}")
       subtotal = subtotal - discount

taxtotal = subtotal * 0.06 
total = taxtotal + subtotal 

print(f"Sales Tax: ${taxtotal:.2f}")  
print(f"Total: ${total:.2f}")