num = input("Enter comma-separated numbers: ")


num_list = num.split(',')

# Create a tuple from the list
num_tuple = tuple(num_list)

# Print the results
print("List:", num_list)
print("Tuple:", num_tuple)