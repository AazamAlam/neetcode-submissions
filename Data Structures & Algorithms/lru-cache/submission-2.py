class LRUCache:
    #Brainstormed: priority put next to the thing, difficult in practice to retrieve 0 priority from dictionary
    # Ordered queue, also very costly due to the requirement of shifting entire list, although possible from time cost
    def __init__(self, capacity: int):
        self.size = capacity
        self.LRU = deque()
        self.cache = {}

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        
        self.LRU.remove(key)
        self.LRU.append(key)
        return self.cache[key]

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.LRU.remove(key) #delete old entry
        elif len(self.cache) == self.size: #make room
            remove = self.LRU.popleft()
            del self.cache[remove]
            #print(remove, self.cache)
        self.LRU.append(key)
        self.cache[key] = value
            
    """
    def updatepriority(self, priority):
        for key in self.cache:
            if self.cache[key][0] > priority:
                self.cache[key][0] -= 1
            elif self.cache[key][0] == priority:
                self.cache[key][0] == self.count - 1
    """