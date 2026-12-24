class TimeMap:
    #assumption set will be received in order
    def __init__(self):
        self.storage = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.storage:
            self.storage[key] = ([], [])
        self.storage[key][0].append(value)
        self.storage[key][1].append(timestamp)

    def get(self, key: str, timestamp: int) -> str:
        l = 0
        if key not in self.storage:
            return ""
        r = len(self.storage[key][1]) - 1
        
        while (l <= r):
            mid = (l + r) // 2
            curr = self.storage[key][1][mid]
            if curr == timestamp:
                return self.storage[key][0][mid]
            elif curr < timestamp:
                l = mid + 1
            else:
                r = mid - 1
        
        if r == -1:
            return ""

        if (l == (len(self.storage[key][1])) or self.storage[key][1][l] > timestamp):
            l = l - 1
        
        return self.storage[key][0][l]
