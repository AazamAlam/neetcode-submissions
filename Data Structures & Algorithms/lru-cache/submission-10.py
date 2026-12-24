class Node:
    def __init__(self, key, val, prev, next):
        self.key = key
        self.prev = prev
        self.next = next
        self.val = val #val is useful

class LRUCache:
    #tips, utilize dummy nodes
    
    def __init__(self, capacity: int):
        self.size = capacity
        self.cache = {}
        self.left, self.right = Node(0, 0, None, None), Node(0, 0, None, None)
        self.left.next = self.right
        self.right.prev = self.left

    def insert(self, node): #inserts at right
        prev, nxt = self.right.prev, self.right
        prev.next = node
        node.prev = prev
        nxt.prev = node
        node.next = nxt

    def remove(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev

    def get(self, key: int) -> int:
        if key in self.cache:
            #move to right
            self.remove(self.cache[key])
            self.insert(self.cache[key])
            return self.cache[key].val
        return -1

    def put(self, key: int, value: int) -> None:
        if key not in self.cache:
            self.cache[key] = Node(key, value, None, None)
        else:
            self.cache[key].val = value
            self.remove(self.cache[key])
        
        self.insert(self.cache[key])

        if len(self.cache) > self.size:
            del self.cache[self.left.next.key]
            self.remove(self.left.next)

        
    
        
