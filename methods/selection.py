class SelectionSort:
    def __init__(self, data=[]):
        self.data = data

    def _snapshot(self, values, active=(), found=None, message=""):
        return {
            "values": values.copy(),
            "active": set(active),
            "found": found,
            "message": message
        }
   
    def _selection_trace(self, values):
        snapshots = [self._snapshot(values, message="Start: Selection Sort")]
        n = len(values)
        for i in range(n):
            min_index = i
            snapshots.append(self._snapshot(values, (i,), message=f"Choose position {i + 1} as candidate"))
            for j in range(i + 1, n):
                snapshots.append(self._snapshot(values, (min_index, j), message=f"Compare minimum at {min_index + 1} with position {j + 1}"))
                if values[j] < values[min_index]:
                    min_index = j
                    snapshots.append(self._snapshot(values, (i, min_index), message=f"New minimum found at position {min_index + 1}"))
            if i != min_index:
                values[i], values[min_index] = values[min_index], values[i]
                snapshots.append(self._snapshot(values, (i, min_index), message=f"Move minimum to position {i + 1}"))
        snapshots.append(self._snapshot(values, message="Selection Sort complete"))
        return snapshots
    
    def sort(self):
        sorted_data = self.data.copy()
        n = len(sorted_data)
        for i in range(n):
            # Assume the minimum is the first element
            min_index = i
            for j in range(i + 1, n):
                # Update min_index if the element at j is smaller than the current minimum
                if sorted_data[j] < sorted_data[min_index]:
                    min_index = j
            # Swap the found minimum element with the first element
            sorted_data[i], sorted_data[min_index] = sorted_data[min_index], sorted_data[i]
        return sorted_data