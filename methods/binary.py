class BinarySearch:
    def __init__(self, arr):
        self.arr = arr
        self.left = 0
        self.right = len(arr) - 1
        self.mid = None
        self.target = None
        self.found_index = -1

    def set_target(self, target):
        self.target = target
        self.left = 0
        self.right = len(self.arr) - 1
        self.found_index = -1

    def step(self):
        if self.left <= self.right:
            self.mid = self.left + (self.right - self.left) // 2

        # Check if the target is present at mid
        if self.arr[self.mid] == self.target:
            self.found_index = self.mid
            return self.found_index
        # If target is greater, ignore left half
        elif self.arr[self.mid] < self.target:
            self.left = self.mid + 1
        # If target is smaller, ignore right half
        else:
            self.right = self.mid - 1
        return -1  # Target not found in this step