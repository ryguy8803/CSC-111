import csv

def read_dictionary(filename, key_column_index):
    """Read the contents of a CSV file into a compound
    dictionary and return the dictionary.

    Parameters
        filename: the name of the CSV file to read.
        key_column_index: the index of the column
            to use as the keys in the dictionary.
    Return: a compound dictionary that contains
        the contents of the CSV file.
    """
    products_dict = {}
    try:
        with open(filename, 'rt') as file:
            reader = csv.reader(file)
            next(reader)  # Skip the header row
            for row in reader:
                key = row[key_column_index]
                products_dict[key] = row
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found.")
    except Exception as e:
        print(f"An error occurred: {e}")
    return products_dict

def main():
    products_dict = read_dictionary("products.csv", 0)
    print(products_dict)

    try:
        with open("request.csv", 'rt') as request_file:
            request_reader = csv.reader(request_file)
            next(request_reader)  # Skip the header row
            for row in request_reader:
                product_number = row[0]
                quantity = int(row[1])

                if product_number in products_dict:
                    product_info = products_dict[product_number]
                    product_name = product_info[1]
                    price = float(product_info[2])
                    print(f"Product: {product_name}, Quantity: {quantity}, Price: ${price:.2f}")
                else:
                    print(f"Product number {product_number} not found in products list.")

    except FileNotFoundError:
        print("Error: request.csv not found.")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()