class BinarySearch:
    def _snapshot(self, values, active=(), found=None, message=""):
        return {
            "values": values.copy(),
            "active": set(active),
            "found": found,
            "message": message
        }
    
    def _binary_trace(self, values, target):
        snapshots = [self._snapshot(values, message=f"Start: Binary Search for {target}")]
        left = 0
        right = len(values) - 1
        while left <= right:
            mid = left + (right - left) // 2
            snapshots.append(self._snapshot(values, (mid,), message=f"Check middle position {mid + 1}: {values[mid]}"))
            if values[mid] == target:
                snapshots.append(self._snapshot(values, (mid,), mid, f"Found {target} at position {mid + 1}"))
                break
            if values[mid] < target:
                left = mid + 1
                snapshots.append(self._snapshot(values, range(left, right + 1), message=f"Search right half for {target}"))
            else:
                right = mid - 1
                snapshots.append(self._snapshot(values, range(left, right + 1), message=f"Search left half for {target}"))
        return snapshots