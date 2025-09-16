import csv 

def main ():
    i_number_index = 0
    name_index = 1
    
    students_dict = read_dictionary("students.csv", i_number_index) 
    
    id = input("Please enter an I-Number (xx-xxx-xxxx): ")

    inumber = id.replace("-", "")

    if not inumber.isdigit():
        print("Invalid character in I-Number")
    else:
        if len(inumber) < 9:
            print("Invalid I-Number: too few digits")
        elif len(inumber) > 9:
            print("Invalid I-Number: too many digits")
        else:
            
            if inumber not in students_dict:
                print("No such student")
            else:
                value = students_dict[inumber]
                name = value[name_index]
                print(name)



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
    dict = {}
    with open(filename, 'rt') as file:
        reader = csv.reader(file)
        next(reader)
        for line in reader:
            key = line[key_column_index]
            dict[key] = line
    return dict


if __name__ == "__main__":
    main()