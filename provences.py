# Copyright 2020, Brigham Young University-Idaho. All rights reserved.

"""
Write a Python program named provinces.py that reads the contents
of provinces.txt into a list and then modifies the list.
"""

def main():
    
    provinces_list = read_list("provinces.txt")
    provinces_list.pop(0)
    provinces_list.pop()
    for i in range(len(provinces_list)):
        if provinces_list[i] == "AB":
            provinces_list[i] = "Alberta"
    print(provinces_list)
    count = provinces_list.count("Alberta")
    print()
    print(f"Alberta occurs {count} times in the modified list.")


def read_list(filename):
    text_list = []
    with open(filename, "rt") as text_file:
        for line in text_file:
            clean_line = line.strip()
            text_list.append(clean_line)
    return text_list

if __name__ == "__main__":
    main()