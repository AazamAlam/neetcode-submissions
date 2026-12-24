"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        # sweep algorithm
        #intervals.sort(key= lambda i: (i.start, i.end))
        high = 0
        for interval in intervals:
            high = max(interval.start, interval.end, high)
        
        events = [0] * (high + 1)

        for interval in intervals:
            a, b = interval.start, interval.end
            events[a] += 1
            events[b] -= 1
        
        rooms = [0] * (high + 1)
        curr = 0
        for i in range(high + 1):
            curr += events[i]
            rooms[i] = curr
        #print(rooms)
        return max(rooms)