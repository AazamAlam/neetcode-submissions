"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        # intervals.sort(key= lambda i: i.start)
        time = []
        for i in intervals:
            time.append((i.start, 1))
            time.append((i.end, -1))

        time.sort()

        counter = maximum = 0
        for _, a in time:
            counter += a
            maximum = max(counter, maximum)
        
        return maximum

"""
        #MIN is unnecessary (only pop when room is replaced)
        intervals.sort(key = lambda x: x.start)
        heap = []
        for i in intervals:
            if heap and i.start >= heap[0]:
                heapq.heappop(heap) #room freed
            heapq.heappush(heap, i.end)
        return len(heap)
"""

            