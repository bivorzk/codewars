def binary_array_to_number(arr):
    # Convert the list of binary digits to a string
    binary_string = "".join(str(x) for x in arr)
    # Convert the binary string to an integer
    return int(binary_string, 2)