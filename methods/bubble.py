class BubbleSort:
    def __init__(self, arr):
        self.arr = arr
        self.n = len(arr)
        self.i = 0
        self.j = 0
        self.swapped = False

    def step(self):
        if self.i < self.n:
            if self.j < self.n - self.i - 1:
                if self.arr[self.j] > self.arr[self.j + 1]:
                    # Swap the elements
                    self.arr[self.j], self.arr[self.j + 1] = self.arr[self.j + 1], self.arr[self.j]
                    self.swapped = True
                self.j += 1
            else:
                if not self.swapped:
                    # No swaps were made, the array is sorted
                    return True
                # Reset for the next pass
                self.swapped = False
                self.j = 0
                self.i += 1
        return False

    # Optional: A method to perform the entire sort at once
    # This can be useful for testing or if you want to sort without stepping through the process.
    # Use this method berofe calling step() if you want to sort the array completely.
    def bubble_sort(self):
        arr_copy = self.arr.copy()
        n = len(arr_copy)
        for i in range(n):
            # Track if any swaps were made during this pass
            swapped = False
            for j in range(0, n-i-1):
                # Compare adjacent elements
                if arr_copy[j] > arr_copy[j+1]:
                    # Swap if they are in the wrong order
                    arr_copy[j], arr_copy[j+1] = arr_copy[j+1], arr_copy[j]
                    swapped = True
            # If no swaps were made, the array is already sorted
            if not swapped:
                break
        return arr_copy