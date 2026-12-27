class LinearSearch:
    def __init__(self, arr):
        self.arr = arr
        self.current_index = 0
        self.target = None
        self.found_index = -1

    def set_target(self, target):
        self.target = target
        self.current_index = 0
        self.found_index = -1

    def step(self):
        if self.current_index < len(self.arr):
            if self.arr[self.current_index] == self.target:
                self.found_index = self.current_index
                return True  # Target found
            else:
                self.current_index += 1
                return False  # Continue searching
        else:
            return False  # Target not found in the array

    def is_finished(self):
        return self.found_index != -1 or self.current_index >= len(self.arr)