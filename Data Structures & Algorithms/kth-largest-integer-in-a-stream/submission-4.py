class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.arr = nums
        self.k = k
        heapq.heapify(self.arr)

    def add(self, val: int) -> int:
        heapq.heappush(self.arr, val)
        print(self.arr)
        popped = []
        for i in range(len(self.arr) - self.k):
            popped.append(heapq.heappop(self.arr))

        result = heapq.heappop(self.arr)
        heapq.heappush(self.arr, result)

        for i in range(len(popped)):
            heapq.heappush(self.arr, popped.pop())
        
        return result