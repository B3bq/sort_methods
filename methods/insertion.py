class InsertionSort:
    def __init__(self, arr):
        self.arr = arr
        self.n = len(arr)  

    def next_step(self):
        for i in range(1, self.n):
            element = self.arr[i]
            j = i - 1
            while j >= 0 and self.arr[j] > element:
                self.arr[j + 1] = self.arr[j]
                j -= 1
            self.arr[j + 1] = element
        return True

    # Optional: A method to perform the entire sort at once
    # This can be useful for testing or if you want to sort without stepping through the process
    # Use this method before calling next_step() if you want to sort the array completely
    def insertion_sort(self):
        arr_copy = self.arr.copy()
        for i in range(self.n):
            element = arr_copy[i]
            j = i - 1
            while j >= 0 and arr_copy[j] > element:
                arr_copy[j + 1] = arr_copy[j]
                j = j - 1
            arr_copy[j + 1] = element
        return arr_copy