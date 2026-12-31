class BubbleSort:
    def __init__(self, arr=[]):
        self.arr = arr
        self.swapped = False

    def _snapshot(self, values, active=(), found=None, message=""):
        return {
            "values": values.copy(),
            "active": set(active),
            "found": found,
            "message": message
        }
   
    def bubble_trace(self, values):
        snapshots = [self._snapshot(values, message="Start: Bubble Sort")]
        n = len(values)
        for i in range(n):
            swapped = False
            for j in range(n - i - 1):
                snapshots.append(self._snapshot(values, (j, j + 1), message=f"Compare positions {j + 1} and {j + 2}"))
                if values[j] > values[j + 1]:
                    values[j], values[j + 1] = values[j + 1], values[j]
                    swapped = True
                    snapshots.append(self._snapshot(values, (j, j + 1), message=f"Swap positions {j + 1} and {j + 2}"))
            if not swapped:
                break
        snapshots.append(self._snapshot(values, message="Bubble Sort complete"))
        return snapshots

    # Optional: A method to perform the entire sort at once
    # This can be useful for testing or if you want to sort without stepping through the process
    # Use this method berofe calling step() if you want to sort the array completely
    def sort(self):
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