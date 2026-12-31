class LinearSearch:
    def _snapshot(self, values, active=(), found=None, message=""):
        return {
            "values": values.copy(),
            "active": set(active),
            "found": found,
            "message": message
        }
        
    def _linear_trace(self, values, target):
        snapshots = [self._snapshot(values, message=f"Start: Linear Search for {target}")]
        for i, value in enumerate(values):
            if value == target:
                snapshots.append(self._snapshot(values, (i,), i, f"Found {target} at position {i + 1}"))
                break
            snapshots.append(self._snapshot(values, (i,), message=f"Check position {i + 1}: {value}"))
        return snapshots