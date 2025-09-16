import csv
from datetime import datetime, timedelta

def main():
    tax = 0
    total = 0
    sub_total = 0
    total_item = 0
    product_id = 0
    name_index = 1
    price_index = 2
    current_date_and_time = datetime.now()

    try:
        products_dict = read_dictionary("products.csv", product_id)

        print("Food Emporium")#prints store naame
        
        #opens request.csv to get order and calculates ammount of items
        with open("request.csv", 'rt') as file:
            reader = csv.reader(file)
            next(reader)
            for line in reader:
                product_number = line[0]
                quantity = int(line[1])
                total_item += quantity

                # goes through the product info and calculates subtotal, tax and total and prints each item out
                try:
                    product_info = products_dict[product_number]
                    product_name = product_info[1]
                    price = float(product_info[2])
                    sub_total += price * quantity
                    tax = (sub_total * 0.06)
                    total = tax + sub_total
                    print(f"Product: {product_name}, Quantity: {quantity}, Price: ${price:.2f}")

                except KeyError:
                    print(f"Error: Product number '{product_number}' not found in products.csv.")
                
                except FileNotFoundError as e:
                    print(f"Error: missing file\n{e}")

        # print out all info
        print(f"You've ordered a total of {total_item} items")
        print(f"Sub Total: {sub_total:.2f}")
        print(f"Sales Tax: {tax:.2f}")
        print(f"Total: {total:.2f}")
        print()
        print("Thank you for shopping at Food Emporium!")
        print(f"{current_date_and_time:%Y-%m-%d %I:%M %p}")
        return_by_date = current_date_and_time + timedelta(days=7)
        print(f"Return by: {return_by_date:%Y-%m-%d}")

    except FileNotFoundError as e:
        print(f"Error: File not found: {e.filename}")

def read_dictionary(filename, key_column_index):
    try:
        with open(filename, 'rt') as file:
            products_dict = {}
            reader = csv.reader(file)
            next(reader)
            for row in reader:
                key = row[key_column_index]
                products_dict[key] = row
        return products_dict
    except FileNotFoundError as e:
        print(f"Error: missing file\n{e}")
        

if __name__ == "__main__":
    main()