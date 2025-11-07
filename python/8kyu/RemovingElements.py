def remove_every_other(my_list):
    # Create a new empty list to store the elements that we want to keep
    result = []

    # Loop through the array with an index variable
    for i in range(len(my_list)):
        # If the index is even (0, 2, 4, etc.), append the element to the result list
        if i % 2 == 0:
            result.append(my_list[i])

    # Return the result list
    return result