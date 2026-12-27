class SelectionSort:
    def __init__(self, data):
        self.data = data

    def next_step(self):
        n = len(self.data)
        for i in range(n):
            # Assume the minimum is the first element
            min_index = i
            for j in range(i + 1, n):
                # Update min_index if the element at j is smaller than the current minimum
                if self.data[j] < self.data[min_index]:
                    min_index = j
            # Swap the found minimum element with the first element
            self.data[i], self.data[min_index] = self.data[min_index], self.data[i]
        return True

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