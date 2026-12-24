"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        s, e = [], []
        for i in intervals:
            s.append(i.start)
            e.append(i.end)
        s.sort(), e.sort()
        
        i, j, count, maximum = 0, 0, 0, 0
        while i < len(s):
            if s[i] < e[j]:
                count += 1
                i += 1
            else:
                count -= 1
                j += 1
            maximum = max(count, maximum)
        
        return maximum