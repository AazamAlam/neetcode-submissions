class Node:
    def __init__(self, key, prev, next):
        self.key = key
        self.prev = prev
        self.next = next

class LRUCache:
    def __init__(self, capacity: int):
        self.cache = {}
        self.size = capacity
        self.left, self.right = None, None

    def get(self, key: int) -> int:
        #print("get", key)
        if key not in self.cache:
            return -1
        self.moveToRight(self.cache[key][1])
        return self.cache[key][0]

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.moveToRight(self.cache[key][1])
        else:
            if len(self.cache) == self.size:
                print("Deleting key", self.deleteLeft())
            self.cache[key] = [value, Node(key, None, None)]
            self.addToRight(self.cache[key][1])

        self.cache[key][0] = value
            
    
    def moveToRight(self, node):
        if node == self.right:
            return
        if node == self.left:
            self.left = self.left.next
        if node.prev:
            node.prev.next = node.next
        if node.next:
            node.next.prev = node.prev
        self.addToRight(node)
    
    def addToRight(self, node):
        #print(node.key)
        if not self.right:
            self.right = self.left = node
            return
        node.prev = self.right
        self.right.next = node
        self.right = self.right.next
        node.next = None
        #print("key of right", self.right.key)
    
    def deleteLeft(self):
        if not self.left:
            #print("no self.left")
            return
        temp = self.left.key
        del self.cache[self.left.key]
        #print(self.cache)
        self.left = self.left.next
        return temp

