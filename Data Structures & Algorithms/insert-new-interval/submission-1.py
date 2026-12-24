class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        start, end = newInterval[0], newInterval[1]
        res = []
        for i in range(len(intervals)):
            a, b = intervals[i][0], intervals[i][1]
            if end < a: #prior interval
                res.append([start,end])
                return res + intervals[i:]
            elif start > b: #post interval
                res.append([a,b])
            else:
                #overlapping interval
                #print("overlap", i)
                start, end = min(a, start), max(b, end)
                #print(start, end)
            
        res.append([start, end]) #not a prior interval until now
        return res
        