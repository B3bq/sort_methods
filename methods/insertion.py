class InsertionSort:
    def __init__(self, arr=[]):
        self.arr = arr

    def _snapshot(self, values, active=(), found=None, message=""):
        return {
            "values": values.copy(),
            "active": set(active),
            "found": found,
            "message": message
        }
    
    def _insertion_trace(self, values):
        snapshots = [self._snapshot(values, message="Start: Insertion Sort")]
        n = len(values)
        for i in range(1, n):
            key = values[i]
            j = i - 1
            snapshots.append(self._snapshot(values, (i,), message=f"Insert value {key}"))
            while j >= 0 and values[j] > key:
                values[j + 1] = values[j]
                snapshots.append(self._snapshot(values, (j, j + 1), message=f"Move {values[j]} one position right"))
                j -= 1
            values[j + 1] = key
            snapshots.append(self._snapshot(values, (j + 1,), message=f"Place value {key} at position {j + 2}"))
        snapshots.append(self._snapshot(values, message="Insertion Sort complete"))
        return snapshots

    # Optional: A method to perform the entire sort at once
    # This can be useful for testing or if you want to sort without stepping through the process
    # Use this method before calling next_step() if you want to sort the array completely
    def insertion_sort(self):
        arr_copy = self.arr.copy()
        n = len(arr_copy)
        for i in range(n):
            element = arr_copy[i]
            j = i - 1
            while j >= 0 and arr_copy[j] > element:
                arr_copy[j + 1] = arr_copy[j]
                j = j - 1
            arr_copy[j + 1] = element
        return arr_copy