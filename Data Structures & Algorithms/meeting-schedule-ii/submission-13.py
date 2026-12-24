"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        # sweep algorithm optimized
        events = defaultdict(int)

        for i in intervals:
            events[i.start] += 1
            events[i.end] -= 1
        largest = 0
        count = 0
        for i in sorted(events.keys()):
            count += events[i]
            largest = max(count, largest)
        
        return largest