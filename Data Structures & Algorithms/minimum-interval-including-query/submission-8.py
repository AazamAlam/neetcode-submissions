class Solution:
    def minInterval(self, intervals: List[List[int]], queries: List[int]) -> List[int]:
        intervals.sort(key= lambda i: (i[0], i[1]))
        alias = queries.copy()
        alias.sort()

        
        heap = []
        lengths = {}
        j = 0

        for q in alias:
            while j < len(intervals):
                i = intervals[j]
                length = i[1] - i[0] + 1
                if i[0] > q:
                    break
                heapq.heappush(heap, (length, i[1])) #length, endpoint
                j+=1
            
            while heap and heap[0][1] < q: #endpoint is smaller than query (for stale elements)
                heapq.heappop(heap)
            
            lengths[q] = heap[0][0] if heap else -1

        return [lengths[q] for q in queries]
            