def stray(arr):
    result = arr[0]
    for i in range(1, len(arr)):
        result = result ^ arr[i]
    return result