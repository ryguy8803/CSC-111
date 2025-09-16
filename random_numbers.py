import random
def main():
    numbers = [16.2, 75.1, 52.3]
    
    print("Initial numbers:", numbers)

    append_random_numbers(numbers)  # Add one number
    print("After adding one number:", numbers)

    append_random_numbers(numbers, 3)  # Add three numbers
    print("After adding three numbers:", numbers)

def append_random_numbers(numbers_list, quantity=1): 
    for i in range(quantity):
        random_number = round(random.uniform(0, 100), 1)  # Generate and round
        numbers_list.append(random_number)

if __name__ == "__main__":
    main()
