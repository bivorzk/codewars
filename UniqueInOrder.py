def unique_in_order(sequence):
    result = []
    last_item = None

    for item in sequence:
        if item != last_item:
            result.append(item)
            last_item = item

    return result