"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        intervals.sort(key = lambda x: x.start)
        heap = []
        MIN = 0
        for i in intervals:
            if heap and i.start >= heap[0]:
                heapq.heappop(heap) #room freed
            heapq.heappush(heap, i.end)
            MIN = max(len(heap), MIN)
        return MIN
            