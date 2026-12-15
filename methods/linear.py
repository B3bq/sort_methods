def linear_sort(arr):
    # Create a count array to store the count of each unique element
    count = [0] * (max(arr) + 1)

    # Store the count of each element in the count array
    for num in arr:
        count[num] += 1

    # Build the sorted array
    sorted_arr = []
    for i in range(len(count)):
        sorted_arr.extend([i] * count[i])

    return sorted_arr