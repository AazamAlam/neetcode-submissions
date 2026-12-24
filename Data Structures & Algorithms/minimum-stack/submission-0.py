class MinStack:

    def __init__(self):
        self.stack = []

    def push(self, val: int) -> None:
        if self.stack:
            minimum = min(val, self.stack[-1][1])
        else:
            minimum = val
        self.stack.append((val, minimum)) #second parameter shows smallest number seen so far

    def pop(self) -> None:
        self.stack.pop()

    def top(self) -> int:
        return self.stack[-1][0]

    def getMin(self) -> int:
        return self.stack[-1][1]
        
