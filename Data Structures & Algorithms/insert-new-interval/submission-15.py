class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        start, end = newInterval[0], newInterval[1]
        res = []
        for i in range(len(intervals)):
            a, b = intervals[i][0], intervals[i][1]

            if (a <= end and b >= start):
                start, end = min(a, start), max(b, end)
            elif (a <= b):
                res.append([a, b])
        
        pos = len(res)
        for i in range(len(res)):
            if res[i][0] > start:
                pos = i
                break
        res.insert(pos, [start,end])
        return res
        