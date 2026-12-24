"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        if not intervals:
            return True
        timings = []
        for interval in intervals:
            timings.append([interval.start, interval.end])
        timings.sort()
        prevEnd = timings[0][1]

        for interval in timings[1:]:
            if interval[0] < prevEnd:
                return False
            prevEnd = interval[1]
        
        return True